from app.shared.clock import utc_now
from contextlib import asynccontextmanager
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
import hashlib
import secrets
import os
import re
import smtplib
import ssl
import time
from email.message import EmailMessage
from itsdangerous import URLSafeTimedSerializer, BadSignature

import bcrypt
from fastapi import Depends, FastAPI, Form, HTTPException, Query, Request
from fastapi.responses import JSONResponse, RedirectResponse
from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload
from starlette.middleware.sessions import SessionMiddleware

from app.infrastructure.config import APP_URL, DATABASE_MODE, DATABASE_URL, LOGIN_RATE_LIMIT, LOGIN_RATE_WINDOW_SECONDS, REMEMBER_DAYS, RESET_MAIL_DIR, RESET_MAIL_MODE, RESET_TOKEN_MINUTES, SESSION_COOKIE, SESSION_MINUTES, SESSION_SECRET, SESSION_SECURE
from app.infrastructure.db import Base, engine, get_db
from app.infrastructure.models import Action, Afterprint, AfterprintStage, Blank, BlankAfterprint, BlankImagesetter, Compile, CompileStage, Material, Option, OtherWork, Paper, PaperFormat, Prepress, Price, Printer, PrinterProcess, PrinterProcessStage, Redaction, Service, User, Order, OrderCompile, OrderMarkup, OrderOtherWork, OrderPrepress, OrderRedaction, PasswordReset
from app.shared.navigation import build_navigation
from app.orders.orders import _decimal, normalize_blank_price, normalize_blank_production, serialize_blank, blank_metadata, calculate_afterprint, calculate_blank, calculate_order, calculate_printer, calculation_input_errors, create_order, list_metadata, orders_query, resolve_price, serialize_history, serialize_order, serialize_order_detail, validate_blank_references, validate_order_references, validate_order_values
from app.accounting.payroll import register_payroll_routes
from app.administration.csrf import CSRF_COOKIE, CSRFMiddleware, token_for_session
from app.infrastructure.bootstrap import initialize_database
from app.infrastructure.diagnostics import database_diagnostics
from app.infrastructure.config import PRODUCTION, LOGIN_LIMIT_DB
from app.administration.login_limits import reserve_attempt, clear_attempts
from app.infrastructure.config import PUBLIC_REGISTRATION_ENABLED
from app.orders.order_authorization import order_capabilities
from app.administration.admin_safety import security_writer
from app.production.blank_afterprints import normalize_afterprints
from app.orders.orders import activate_operation_markup, MARKUP_TYPES, unchanged_historical
from app.orders.other_work import save_other_work, serialize_other_work
from app.administration.credentials import revoke_credentials
from app.administration.auth_abuse import AuthBodyLimitMiddleware, guard as guard_auth_abuse


def require_staff_admission(request: Request, db: Session = Depends(get_db)):
    """Fail closed for business routes, including compatibility aliases."""
    path = request.url.path
    if path in {"/", "/health", "/api/health", "/api/session", "/session", "/api/csrf-token"} or path.startswith(("/auth/", "/api/auth/", "/password/", "/api/password/")):
        return
    user = current_user(request, db)
    if user is None:
        from app.administration.security_audit import record_admission_denial
        record_admission_denial(db, request, None)
        raise HTTPException(status_code=401, detail="unauthorized")
    if user.role is None or not user.role.permissions:
        from app.administration.security_audit import record_admission_denial
        record_admission_denial(db, request, user)
        raise HTTPException(status_code=403, detail="staff_approval_required")
    from app.orders.order_authorization import require_order_action, require_order_resource
    require_order_action(request, user)
    require_order_resource(request, user, db)


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    from app.administration.security_audit import initialize as initialize_security_audit
    with Session(engine) as db:
        initialize_security_audit(__import__('pathlib').Path(__import__('os').getenv('SECURITY_AUDIT_DB', '/app/data/security-audit.db')))
    yield


app = FastAPI(
    dependencies=[Depends(require_staff_admission)],
    title="Typography Backend",
    description="Compatibility backend for the legacy typography application.",
    version="0.1.0",
    lifespan=lifespan,
)
app.add_middleware(CSRFMiddleware)
app.add_middleware(AuthBodyLimitMiddleware)
app.add_middleware(
    SessionMiddleware,
    secret_key=SESSION_SECRET,
    session_cookie=SESSION_COOKIE,
    max_age=SESSION_MINUTES * 60,
    same_site="lax",
    https_only=SESSION_SECURE,
)

_login_attempts: dict[str, list[float]] = {}


def login_rate_limited(key: str) -> bool:
    if PRODUCTION:
        return not reserve_attempt(LOGIN_LIMIT_DB, key, LOGIN_RATE_LIMIT, LOGIN_RATE_WINDOW_SECONDS)
    now = time.monotonic()
    attempts = [stamp for stamp in _login_attempts.get(key, []) if now - stamp < LOGIN_RATE_WINDOW_SECONDS]
    _login_attempts[key] = attempts
    return len(attempts) >= LOGIN_RATE_LIMIT


def record_login_failure(key: str) -> None:
    if PRODUCTION:
        return  # Attempts are reserved atomically before password verification.
    attempts = _login_attempts.setdefault(key, [])
    attempts.append(time.monotonic())


def current_user(request: Request, db: Session) -> User | None:
    user_id = request.session.get("user_id")
    user = db.scalar(
        select(User)
        .options(joinedload(User.role))
        .where(User.id == user_id, User.fired.is_(False), User.deleted_at.is_(None))
    )
    if user is not None:
        version = request.session.get("password_version")
        if (isinstance(version, str) and
                secrets.compare_digest(version, hashlib.sha256(user.password.encode()).hexdigest()) and
                request.session.get('security_stamp') == user.security_stamp):
            return user
        request.session.clear()
    remember = request.cookies.get("typography_remember")
    if not remember:
        return None
    try:
        remember = URLSafeTimedSerializer(SESSION_SECRET, salt="remember").loads(remember, max_age=REMEMBER_DAYS * 86400)
        if not isinstance(remember, str):
            return None
    except BadSignature:
        return None
    digest = hashlib.sha256(remember.encode()).hexdigest()
    user = db.scalar(select(User).options(joinedload(User.role)).where(
        User.remember_token == digest, User.fired.is_(False), User.deleted_at.is_(None)
    ))
    if user:
        request.session["user_id"] = user.id
        request.session["password_version"] = hashlib.sha256(user.password.encode()).hexdigest()
        request.session['security_stamp'] = user.security_stamp
    return user


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/system/database", tags=["system"])
def database_status(request: Request, db: Session = Depends(get_db)):
    if PRODUCTION:
        user = current_user(request, db)
        if not user or not user.has_permission('view_menu_options_permissions'):
            return JSONResponse({'error': 'forbidden'}, status_code=403 if user else 401)
    return {"mode": DATABASE_MODE, "url": DATABASE_URL.split("@")[-1] if DATABASE_MODE == "mysql" else DATABASE_URL}


@app.get("/api/system/diagnostics", tags=["system"])
def system_diagnostics(request: Request, db: Session = Depends(get_db)):
    if PRODUCTION:
        user = current_user(request, db)
        if not user or not user.has_permission('view_menu_options_permissions'):
            return JSONResponse({'error': 'forbidden'}, status_code=403 if user else 401)
    return database_diagnostics(engine)


PRICEABLE_TYPES = {
    "services": (Service, "App\\Service"),
    "paper": (Paper, "App\\Paper"),
    "print": (PrinterProcessStage, "App\\PrinterProcessStage"),
    "materials": (Material, "App\\Material"),
    "afterprint": (AfterprintStage, "App\\AfterprintStage"),
    "prepress": (Prepress, "App\\Prepress"),
    "redaction": (Redaction, "App\\Redaction"),
    "compile": (Compile, "App\\Compile"),
    "compiles": (CompileStage, "App\\CompileStage"),
}


def priceable_info(kind: str):
    return PRICEABLE_TYPES.get(kind)


PRICE_TITLES = {
    "services": "услуги подрядчиков", "paper": "бумагу", "print": "этап печати",
    "materials": "материалы", "afterprint": "постпечать", "prepress": "работы по дизайну/препресс",
    "redaction": "работы по редактуре", "compile": "работы по сборке", "compiles": "этапы сборки",
}


def price_reference_label(db: Session, kind: str, row) -> str:
    parts = []
    if kind == "print":
        process = db.get(PrinterProcess, row.printer_process_id)
        printer = db.get(Printer, process.printer_id) if process else None
        parts = [printer.title if printer else "", process.title if process else ""]
    elif kind == "afterprint":
        parent = db.get(Afterprint, row.afterprint_id)
        parts = [parent.title if parent else ""]
    elif kind == "compiles":
        parent = db.get(Compile, row.compile_id)
        parts = [parent.title if parent else ""]
    return " - ".join(part for part in [*parts, row.title] if part)


def require_price_permission(request: Request, db: Session, permission: str) -> User | JSONResponse:
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if not user.has_permission(permission):
        return JSONResponse({"error": "forbidden"}, status_code=403)
    return user


def serialize_price(price: Price) -> dict:
    return {"id": price.id, "amount": str(price.amount), "currency": price.currency, "actual_since": price.actual_since.isoformat() if price.actual_since else None, "actual_from": price.actual_from, "item": price.item or ""}


def validated_price(payload: dict) -> dict:
    amount = Decimal(str(payload["amount"]))
    if not amount.is_finite() or payload["currency"] not in {"RUB", "USD", "EUR"}:
        raise ValueError("Invalid price")
    threshold = Decimal(str(payload["actual_from"]))
    if not threshold.is_finite() or threshold != threshold.to_integral_value():
        raise ValueError("Invalid quantity threshold")
    raw_date = payload["actual_since"]
    try:
        effective = __import__("datetime").datetime.strptime(raw_date, "%Y-%m-%d").date()
    except ValueError:
        effective = __import__("datetime").datetime.strptime(raw_date, "%d.%m.%Y").date()
    return {"amount": amount, "currency": payload["currency"], "actual_from": int(threshold), "actual_since": effective}


@app.get("/api/pricing/catalog/{kind}", tags=["pricing"])
def price_catalog(kind: str, request: Request, page: int = Query(1, ge=1), db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    info = priceable_info(kind)
    if info is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    model, _ = info
    query = select(model).where(model.deleted_at.is_(None))
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    rows = db.scalars(query.order_by(model.id).offset((page - 1) * 50).limit(50)).all()
    return {"items": [{"id": row.id, "title": price_reference_label(db, kind, row), "current_price": str(resolve_price(db, info[1], row.id)["amount"])} for row in rows], "heading": f"Цены на {PRICE_TITLES[kind]}", "can_edit": user.has_permission("edit_price"), "page": page, "last_page": max(1, (total + 49) // 50)}


@app.post("/api/prices/{kind}/{item_id}/create", tags=["pricing"])
def price_create_default(kind: str, item_id: int, request: Request, db: Session = Depends(get_db)):
    # Legacy GET create saves a default row before showing the editor. The SPA
    # performs that mutation via POST, retaining browser URL and row semantics.
    return price_create(kind, item_id, request, {
        "amount": "0", "currency": "RUB", "actual_from": 0,
        "actual_since": __import__("datetime").date.today().isoformat(),
    }, db)


@app.get("/api/prices/{kind}/{item_id}/records/{price_id}", tags=["pricing"])
def price_record_detail(kind: str, item_id: int, price_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    info = priceable_info(kind)
    row = db.get(Price, price_id)
    reference = db.get(info[0], item_id) if info else None
    if not reference or not row or row.priceable_type != info[1] or row.priceable_id != item_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    return {"price": serialize_price(row), "title": price_reference_label(db, kind, reference), "heading": f"Цена на {PRICE_TITLES[kind]}", "can_edit": user.has_permission("edit_price"), "can_delete": user.has_permission("delete_price")}


@app.get("/api/prices/{priceable_type}/{priceable_id}/records", tags=["pricing"])
def price_records(priceable_type: str, priceable_id: int, request: Request, sort: str = Query("id"), order: str = Query("desc"), page: int = Query(1, ge=1), per_page: int = Query(30, ge=1), db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    info = priceable_info(priceable_type)
    if info is None or db.get(info[0], priceable_id) is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    column = getattr(Price, sort if sort in {"id", "amount", "currency", "actual_since", "actual_from"} else "id")
    query = select(Price).where(Price.priceable_type == info[1], Price.priceable_id == priceable_id)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    rows = db.scalars(query.order_by(column.asc() if order == "asc" else column.desc()).offset((page - 1) * per_page).limit(per_page)).all()
    return {"items": [serialize_price(row) for row in rows], "title": price_reference_label(db, priceable_type, db.get(info[0], priceable_id)), "heading": f"Цены на {PRICE_TITLES[priceable_type]}", "priceable_type": priceable_type, "priceable_id": priceable_id, "page": page, "last_page": max(1, (total + per_page - 1) // per_page), "can_edit": user.has_permission("edit_price"), "can_delete": user.has_permission("delete_price")}


@app.post("/api/prices/{priceable_type}/{priceable_id}/records", tags=["pricing"])
def price_create(priceable_type: str, priceable_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    permission = require_price_permission(request, db, "edit_price")
    if isinstance(permission, JSONResponse):
        return permission
    info = priceable_info(priceable_type)
    if info is None or db.get(info[0], priceable_id) is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    try:
        values = validated_price(payload)
    except (KeyError, ValueError, TypeError, InvalidOperation):
        return JSONResponse({"error": "invalid_price"}, status_code=422)
    row = Price(priceable_id=priceable_id, priceable_type=info[1], **values, item="")
    db.add(row)
    db.commit()
    return serialize_price(row)


@app.patch("/api/prices/{priceable_type}/{priceable_id}/records/{price_id}", tags=["pricing"])
def price_update(priceable_type: str, priceable_id: int, price_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    permission = require_price_permission(request, db, "edit_price")
    if isinstance(permission, JSONResponse):
        return permission
    info = priceable_info(priceable_type)
    row = db.get(Price, price_id)
    if info is None or row is None or row.priceable_type != info[1] or row.priceable_id != priceable_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    try:
        values = validated_price(payload)
    except (KeyError, ValueError, TypeError, InvalidOperation):
        return JSONResponse({"error": "invalid_price"}, status_code=422)
    for field, value in values.items():
        setattr(row, field, value)
    db.commit()
    return serialize_price(row)


@app.delete("/api/prices/{priceable_type}/{priceable_id}/records/{price_id}", tags=["pricing"])
def price_delete(priceable_type: str, priceable_id: int, price_id: int, request: Request, db: Session = Depends(get_db)):
    permission = require_price_permission(request, db, "delete_price")
    if isinstance(permission, JSONResponse):
        return permission
    info = priceable_info(priceable_type)
    row = db.get(Price, price_id)
    if info is None or row is None or row.priceable_type != info[1] or row.priceable_id != priceable_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    # Price has no SoftDeletes trait in the original application.
    db.delete(row)
    db.commit()
    return {"status": "ok"}


@app.get("/", tags=["compatibility"])
def root(request: Request, db: Session = Depends(get_db)):
    return RedirectResponse("/orders" if current_user(request, db) else "/auth/login", status_code=303)


@app.get("/api/session", tags=["auth"])
@app.get("/session", tags=["auth"], include_in_schema=False)
def session_info(request: Request, db: Session = Depends(get_db)) -> dict:
    user = current_user(request, db)
    return {
        "authenticated": user is not None,
        "business_access": bool(user and user.role and user.role.permissions),
        "public_registration_enabled": PUBLIC_REGISTRATION_ENABLED,
        "user": ({"id": user.id, "name": user.name, "surname": user.surname, "email": user.email} if user else None),
        "menu": build_navigation(user),
    }


@app.get("/api/options/main", tags=["options"])
def main_options(request: Request, db: Session = Depends(get_db)):
    """Read-only replacement for the legacy OptionsController index action."""
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if not user.has_permission("view_menu_options_main"):
        return JSONResponse({"error": "forbidden"}, status_code=403)
    rows = db.scalars(
        select(Option)
        .where(Option.deleted_at.is_(None))
        .order_by(Option.depart.asc(), Option.title.asc(), Option.id.asc())
    ).all()
    return {"items": [{"id": row.id, "depart": row.depart, "alias": row.alias, "title": row.title, "value": row.value, "actual_since": row.actual_since.isoformat()} for row in rows]}


@app.get("/api/csrf-token", tags=["auth"])
def csrf_token(request: Request):
    token = token_for_session(request)
    response = JSONResponse({"token": token})
    response.set_cookie(CSRF_COOKIE, token, httponly=False, secure=SESSION_SECURE, samesite="lax", max_age=SESSION_MINUTES * 60)
    response.headers['Cache-Control'] = 'no-store'
    return response


@app.get("/auth/users", tags=["auth"])
@app.get("/api/auth/users", tags=["auth"], include_in_schema=False)
def login_users(db: Session = Depends(get_db)) -> dict[str, str]:
    # Keep both compatibility URLs without exposing a public staff directory.
    return JSONResponse({}, headers={'Cache-Control': 'no-store'})


@app.post("/auth/login", tags=["auth"])
@app.post("/api/auth/login", tags=["auth"], include_in_schema=False)
@security_writer
def login(
    request: Request,
    email: str = Form(..., max_length=255),
    password: str = Form(..., max_length=72),
    remember: bool = Form(False),
    db: Session = Depends(get_db),
):
    guard_auth_abuse(request, 'login', email)
    rate_key = f"{request.client.host if request.client else 'unknown'}:{email.strip().lower()}"
    if login_rate_limited(rate_key):
        return JSONResponse({"message": "Слишком много попыток входа. Повторите позднее."}, status_code=429, headers={"Retry-After": str(LOGIN_RATE_WINDOW_SECONDS)})
    user = db.scalar(select(User).where(User.email == email, User.fired.is_(False), User.deleted_at.is_(None)))
    try:
        valid = user is not None and len(password.encode()) <= 72 and bcrypt.checkpw(password.encode(), user.password.encode())
    except ValueError:
        valid = False
    if not valid:
        record_login_failure(rate_key)
        return JSONResponse({"message": "Неверные учетные данные."}, status_code=422)
    _login_attempts.pop(rate_key, None)
    if PRODUCTION:
        clear_attempts(LOGIN_LIMIT_DB, rate_key)
    request.session["user_id"] = user.id
    request.session["password_version"] = hashlib.sha256(user.password.encode()).hexdigest()
    request.session['security_stamp'] = user.security_stamp
    response = RedirectResponse("/orders", status_code=303)
    if remember:
        raw_token = secrets.token_urlsafe(32)
        user.remember_token = hashlib.sha256(raw_token.encode()).hexdigest()
        db.commit()
        signed_token = URLSafeTimedSerializer(SESSION_SECRET, salt="remember").dumps(raw_token)
        response.set_cookie("typography_remember", signed_token, max_age=REMEMBER_DAYS * 86400, httponly=True, secure=SESSION_SECURE, samesite="lax")
    return response


@app.post("/auth/logout", tags=["auth"])
@app.post("/api/auth/logout", tags=["auth"], include_in_schema=False)
@security_writer
def logout(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user:
        revoke_credentials(user)
        db.commit()
    request.session.clear()
    response = RedirectResponse("/auth/login", status_code=303)
    response.delete_cookie("typography_remember")
    return response


def _auth_error(message: str, fields: dict | None = None):
    return JSONResponse({"message": message, "errors": fields or {}}, status_code=422)


@app.post("/auth/register", tags=["auth"])
@app.post("/api/auth/register", tags=["auth"], include_in_schema=False)
@security_writer
def register(
    request: Request,
    name: str = Form(..., max_length=255),
    email: str = Form(..., max_length=255),
    password: str = Form(..., max_length=72),
    password_confirmation: str = Form(..., max_length=72),
    db: Session = Depends(get_db),
):
    guard_auth_abuse(request, 'register', email)
    if not PUBLIC_REGISTRATION_ENABLED:
        return JSONResponse({"error": "registration_disabled", "message": "Регистрация отключена. Обратитесь к администратору."}, status_code=403)
    if current_user(request, db):
        return JSONResponse({"message": "Вы уже вошли в систему."}, status_code=409)
    email = email.strip().lower()
    errors = {}
    if not name.strip() or len(name) > 255: errors["name"] = "Укажите имя."
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email) or len(email) > 255: errors["email"] = "Укажите корректный email."
    if len(password) < 6 or len(password.encode()) > 72 or password != password_confirmation: errors["password"] = "Пароли должны совпадать: минимум 6 символов, максимум 72 байта UTF-8."
    if errors: return _auth_error("Проверьте форму регистрации.", errors)
    # Same validation, hashing work and response for existing/new addresses.
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    if db.scalar(select(User.id).where(User.email == email)) is None:
        try:
            db.add(User(name=name.strip(), email=email, password=hashed))
            db.commit()
        except __import__('sqlalchemy').exc.IntegrityError:
            db.rollback()  # A concurrent registration must not disclose existence.
    return JSONResponse({'message': 'Если регистрация возможна, заявка принята. Обратитесь к администратору.'}, headers={'Cache-Control': 'no-store'})



def _reset_digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def deliver_reset_mail(email: str, token: str):
    message = EmailMessage()
    message["To"] = email
    message["From"] = os.getenv("MAIL_FROM", "typography@localhost")
    message["Subject"] = "Password reset"
    message.set_content(f"Click here to reset your password: {APP_URL}/password/reset/{token}\n")
    if RESET_MAIL_MODE == "file":
        RESET_MAIL_DIR.mkdir(parents=True, exist_ok=True)
        # Random filenames avoid interpreting an email address as a filesystem path.
        with (RESET_MAIL_DIR / f"{secrets.token_hex(16)}.eml").open("x", encoding="utf-8") as file:
            file.write(message.as_string())
    elif RESET_MAIL_MODE == "smtp":
        with smtplib.SMTP(os.environ["MAIL_HOST"], int(os.getenv("MAIL_PORT", "587")), timeout=15) as smtp:
            smtp.starttls(context=ssl.create_default_context())
            if os.getenv("MAIL_USERNAME"):
                smtp.login(os.environ["MAIL_USERNAME"], os.environ["MAIL_PASSWORD"])
            smtp.send_message(message)
    else:
        raise RuntimeError("Password reset mail is not configured")


@app.post("/password/email", tags=["auth"])
@app.post("/api/password/email", tags=["auth"], include_in_schema=False)
@security_writer
def password_email(request: Request, email: str = Form(..., max_length=255), db: Session = Depends(get_db)):
    guard_auth_abuse(request, 'reset-email', email)
    if current_user(request, db):
        return RedirectResponse("/orders", status_code=303)
    email = email.strip().lower()
    if len(email) > 255 or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        return _auth_error("Укажите корректный email.")
    if RESET_MAIL_MODE not in {"file", "smtp"}:
        return JSONResponse({"message": "Отправка почты не настроена."}, status_code=503)
    user = db.scalar(select(User).where(User.email == email, User.deleted_at.is_(None)))
    if user:
        raw_token = secrets.token_urlsafe(48)
        try:
            # Do not replace a valid token until delivery succeeds (MyISAM cannot rollback).
            deliver_reset_mail(email, raw_token)
            existing = db.get(PasswordReset, email)
            if existing:
                existing.token = _reset_digest(raw_token)
                existing.created_at = utc_now()
            else:
                db.add(PasswordReset(email=email, token=_reset_digest(raw_token), created_at=utc_now()))
            db.commit()
        except (OSError, smtplib.SMTPException, RuntimeError, KeyError, ValueError):
            db.rollback()
            import logging
            logging.getLogger(__name__).error('password_reset_delivery_failed')
    return JSONResponse({'message': 'Если учетная запись существует, инструкция отправлена.'}, headers={'Cache-Control': 'no-store'})



@app.post("/password/reset", tags=["auth"])
@app.post("/api/password/reset", tags=["auth"], include_in_schema=False)
@security_writer
def password_reset(
    request: Request, token: str = Form(..., max_length=256), email: str = Form(..., max_length=255), password: str = Form(..., max_length=72), password_confirmation: str = Form(..., max_length=72), db: Session = Depends(get_db)
):
    guard_auth_abuse(request, 'reset', email)
    if current_user(request, db):
        return RedirectResponse("/orders", status_code=303)
    row = db.get(PasswordReset, email.strip().lower())
    if not row or not secrets.compare_digest(row.token, _reset_digest(token)) or utc_now() - row.created_at > timedelta(minutes=RESET_TOKEN_MINUTES):
        return _auth_error("Ссылка для сброса пароля недействительна или устарела.")
    if len(password) < 6 or len(password.encode()) > 72 or password != password_confirmation:
        return _auth_error("Пароли должны совпадать и содержать минимум 6 символов.", {"password": "Неверный пароль."})
    user = db.scalar(select(User).where(User.email == email.strip().lower(), User.deleted_at.is_(None)))
    if not user: return _auth_error("Ссылка для сброса пароля недействительна.")
    from app.administration.credentials import replace_password, discard_password_resets
    discard_password_resets(db, user.email)
    replace_password(user, bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode())
    db.commit()
    return RedirectResponse("/auth/login", status_code=303)


def order_filters(request: Request, **values) -> dict:
    stored = request.session.get("orders_filter", {})
    if values:
        stored.update({key: value for key, value in values.items() if value not in (None, "", [])})
    return stored


def orders_response(
    request: Request,
    db: Session,
    page: int,
    per_page: int,
    sort: str,
    order: str,
    filters: dict,
) -> dict:
    user = current_user(request, db)
    if user is None:
        return {"error": "unauthorized"}
    per_page = per_page if 1 <= per_page <= 100 else 30
    page = max(page, 1)
    statement = orders_query(db, filters, sort, order)
    total = db.scalar(select(func.count()).select_from(statement.subquery())) or 0
    items = db.scalars(statement.offset((page - 1) * per_page).limit(per_page)).unique().all()
    return {
        "title": "Заказы",
        "permissions": order_capabilities(user),
        "items": [serialize_order(item) for item in items],
        "pagination": {"page": page, "per_page": per_page, "total": total, "last_page": max((total + per_page - 1) // per_page, 1)},
        "sort": sort if sort in {"id", "title", "order_type", "bill_id", "user_id", "customer_id", "status_id", "printing", "order_date", "total"} else "id",
        "order": order if order in {"asc", "desc"} else "desc",
        "filter": filters,
        "metadata": list_metadata(db),
    }


@app.get("/api/orders", tags=["orders"])
@app.get("/orders", tags=["compatibility"], include_in_schema=False)
def orders(
    request: Request,
    page: int = Query(1),
    per_page: int = Query(30),
    sort: str = Query("id"),
    order: str = Query("desc"),
    db: Session = Depends(get_db),
):
    result = orders_response(request, db, page, per_page, sort, order, order_filters(request))
    if result.get("error"):
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    return result


@app.post("/api/orders/filter", tags=["orders"])
@app.post("/orders/filter", tags=["compatibility"], include_in_schema=False)
def filter_orders(
    request: Request,
    filter_status: list[int] | None = Form(None),
    filter_date_from: str | None = Form(None),
    filter_date_to: str | None = Form(None),
    filter_number: str | None = Form(None),
    filter_bill: str | None = Form(None),
    filter_manager: str | None = Form(None),
    filter_customer: str | None = Form(None),
    filter_type: str | None = Form(None),
    filter_text: str | None = Form(None),
    flush: str | None = Form(None),
    db: Session = Depends(get_db),
):
    if current_user(request, db) is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if flush:
        request.session.pop("orders_filter", None)
    else:
        request.session["orders_filter"] = {
            "filter_status": filter_status or [],
            "filter_date_from": filter_date_from or "",
            "filter_date_to": filter_date_to or "",
            "filter_number": filter_number or "",
            "filter_bill": filter_bill or "",
            "filter_manager": filter_manager or "",
            "filter_customer": filter_customer or "",
            "filter_type": filter_type or "",
            "filter_text": filter_text or "",
        }
    return {"status": "ok", "filter": request.session.get("orders_filter", {})}


@app.get("/api/orders/add/{order_type}", tags=["orders"])
def order_create_metadata(order_type: str, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    return {"order_type": order_type, "defaults": {"printing": 1 if order_type == "wide" else 1000}, "metadata": list_metadata(db), "permissions": order_capabilities(user)}


def order_format_suggestions(order_type: str, format_prefix: str, db: Session) -> list[str]:
    """Return the legacy format autocomplete values for book/poly orders."""
    if order_type not in {"book", "poly"}:
        return []
    prefix = format_prefix or ""
    paper_formats = db.scalars(
        select(PaperFormat.title)
        .where(PaperFormat.deleted_at.is_(None), PaperFormat.title.like(f"{prefix}%"))
        .limit(20)
    ).all()
    order_formats = db.scalars(
        select(Order.format)
        .where(Order.deleted_at.is_(None), Order.format.like(f"{prefix}%"), Order.format != "")
        .distinct()
        .limit(20)
    ).all()
    return sorted({value for value in [*paper_formats, *order_formats] if value})


@app.get("/api/orders/formats/{order_type}", tags=["orders"])
@app.get("/api/orders/formats/{order_type}/{format_prefix}", tags=["orders"])
@app.get("/orders/formats/{order_type}", tags=["orders"], include_in_schema=False)
@app.get("/orders/formats/{order_type}/{format_prefix}", tags=["orders"], include_in_schema=False)
def order_formats(order_type: str, request: Request, format_prefix: str = "", db: Session = Depends(get_db)):
    if current_user(request, db) is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    return order_format_suggestions(order_type, format_prefix, db)


@app.post("/api/orders/add/{order_type}", tags=["orders"])
def order_create(
    order_type: str,
    request: Request,
    order_title: str = Form("Новый заказ"),
    order_format: str = Form(""),
    order_printing: int | None = Form(None),
    order_volume: str = Form(""),
    order_total: str = Form("0"),
    order_width: str = Form("0"),
    order_height: str = Form("0"),
    db: Session = Depends(get_db),
):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    try:
        validate_order_values({"title": order_title, "format": order_format, "printing": order_printing or (1 if order_type == 'wide' else 1000), "volume": order_volume, "total": order_total, "width": order_width, "height": order_height})
        item = create_order(db, user.id, order_type, {"title": order_title, "format": order_format, "printing": order_printing, "volume": order_volume, "total": order_total, "width": order_width, "height": order_height})
    except (ValueError, ArithmeticError):
        db.rollback()
        return JSONResponse({"error": "invalid_order_amount"}, status_code=422)
    db.add(Action(user_id=user.id, module="Заказы", item_id=item.id, comment="Создан заказ", url=f"orders/{item.id}"))
    db.commit()
    return {"id": item.id, "location": f"/orders/{item.id}"}


@app.get("/api/orders/{order_id}", tags=["orders"])
def order_detail(order_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    from app.shared.resource_reads import readable_resource
    item = readable_resource(db, user, Order, order_id)
    return {**serialize_order_detail(db, item, user.has_permission("view_trashed")),
            "permissions": order_capabilities(user, item)}


@app.get("/api/orders/{order_id}/history", tags=["orders"])
def order_history(order_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    from app.shared.resource_reads import readable_resource
    readable_resource(db, user, Order, order_id)
    return {"items": serialize_history(db, order_id)}


@app.put("/api/orders/{order_id}", tags=["orders"])
@app.post("/api/orders/{order_id}", tags=["orders"], include_in_schema=False)
def order_update(order_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Order, order_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if item is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    original = {"status_id": item.status_id, "user_id": item.user_id, "printing": item.printing, "total": item.total}
    values = payload.get("order", payload)
    try:
        validate_order_values(values, item)
        validate_order_references(db, values, item)
        parsed_amounts = {field: _decimal(values[field]) for field in ("width", "height", "total") if field in values}
        parsed_dates = {field: datetime.strptime(values[field], '%Y-%m-%d').date() if values[field] else None
                        for field in ('order_date', 'prod_date', 'deadline') if field in values}
        markups = values.get('markups', [])
        allowed_markups = set(MARKUP_TYPES.get(item.order_type, MARKUP_TYPES['poly'])) | set(db.scalars(
            select(OrderMarkup.markup_type).where(OrderMarkup.order_id == order_id, OrderMarkup.deleted_at.is_(None))))
        if not isinstance(markups, list) or any(not isinstance(m, dict) or
                m.get('type') not in allowed_markups or
                ('value' in m and (not _decimal(m['value']).is_finite())) or
                ('active' in m and not isinstance(m['active'], bool)) for m in markups):
            raise ValueError('invalid_markups')
    except (ValueError, ArithmeticError, TypeError):
        return JSONResponse({"error": "invalid_order_amount"}, status_code=422)
    for source, target in [("title", "title"), ("format", "format"), ("volume", "volume"), ("printing", "printing"), ("status_id", "status_id"), ("customer_id", "customer_id"), ("user_id", "user_id"), ("bill_id", "bill_id"), ("comment", "comment"), ("files", "files")]:
        if source in values:
            setattr(item, target, values[source])
    for field, amount in parsed_amounts.items():
        setattr(item, field, amount)
    for date_field, parsed in parsed_dates.items():
        setattr(item, date_field, parsed)
    for markup in values.get("markups", []):
        markup_item = db.scalar(select(OrderMarkup).where(OrderMarkup.order_id == order_id, OrderMarkup.markup_type == markup.get("type"), OrderMarkup.deleted_at.is_(None)))
        if markup_item is None:
            markup_item = OrderMarkup(order_id=order_id, markup_type=markup['type'], value=10, active=False)
            db.add(markup_item)
        if markup_item:
            if "value" in markup:
                markup_item.value = markup["value"]
            if "active" in markup:
                markup_item.active = bool(markup["active"])
    if item.order_type == "wide":
        item.format = f"{item.width}x{item.height}"
        item.volume = str((item.width or 0) * (item.height or 0))
    comments = []
    if original["status_id"] != item.status_id:
        comments.append(f"Статус заказа изменен на {item.status.title if item.status else item.status_id}")
    if original["user_id"] != item.user_id:
        manager = db.get(User, item.user_id)
        comments.append(f"Менеджер заказа изменен на {manager.surname} {manager.name}" if manager else "Менеджер заказа изменен")
    if original["printing"] != item.printing:
        comments.append(f"Тираж заказа изменен c {original['printing']} на {item.printing}")
    if original["total"] != item.total:
        comments.append(f"Стоимость заказа изменена c {original['total']} на {item.total}")
    for comment in comments:
        db.add(Action(user_id=user.id, module="Заказы", item_id=item.id, comment=comment, url=f"orders/{item.id}"))
    db.commit()
    return serialize_order_detail(db, item)


@app.post("/api/orders/{order_id}/copy", tags=["orders"])
def order_copy(order_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    user = current_user(request, db)
    source = db.get(Order, order_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if source is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    values = {"title": payload.get("title", source.title), "format": payload.get("format", source.format),
              "printing": payload.get("printing", source.printing), "volume": payload.get("volume", source.volume),
              "width": payload.get("width", source.width), "height": payload.get("height", source.height),
              "total": payload.get("total", source.total), "status_id": payload.get("status_id", source.status_id),
              "user_id": payload.get("user_id", source.user_id), "customer_id": payload.get("customer_id", source.customer_id),
              "bill_id": payload.get("bill_id", source.bill_id)}
    try:
        validate_order_values(values)
        validate_order_references(db, values, source)
        item = create_order(db, user.id, source.order_type, values, source)
    except (ValueError, ArithmeticError, TypeError):
        db.rollback()
        return JSONResponse({"error": "invalid_order_reference"}, status_code=422)
    # Preserve the operational content of an order copy while keeping deleted
    # historical children out of the new order.
    source_markups = db.scalars(select(OrderMarkup).where(OrderMarkup.order_id == source.id, OrderMarkup.deleted_at.is_(None))).all()
    target_markups = {markup.markup_type: markup for markup in db.scalars(select(OrderMarkup).where(OrderMarkup.order_id == item.id)).all()}
    for markup in source_markups:
        target = target_markups.get(markup.markup_type)
        if target:
            target.value = markup.value
            target.active = markup.active
    for model, foreign_key in OPERATION_MODELS.values():
        for operation in db.scalars(select(model).where(model.order_id == source.id, model.deleted_at.is_(None))).all():
            operation_reference = getattr(operation, foreign_key)
            if model is OrderOtherWork:
                source_work = db.get(OtherWork, operation_reference)
                if source_work is not None:
                    copied_work = OtherWork(title=source_work.title)
                    db.add(copied_work)
                    db.flush()
                    current_price = db.get(Price, operation.price_id) if operation.price_id is not None else None
                    copied_price_id = None
                    if current_price is not None:
                        copied_price = Price(priceable_id=copied_work.id, priceable_type=current_price.priceable_type, amount=current_price.amount, currency=current_price.currency, actual_from=0, actual_since=date(1970, 1, 1))
                        db.add(copied_price)
                        db.flush()
                        copied_price_id = copied_price.id
                    operation_reference = copied_work.id
                    values = {"order_id": item.id, foreign_key: operation_reference, "quantity": operation.quantity, "price_id": copied_price_id}
                else:
                    continue
            else:
                values = {"order_id": item.id, foreign_key: operation_reference, "quantity": operation.quantity, "price_id": getattr(operation, "price_id", None)}
            if model is OrderCompile:
                values["fitting"] = operation.fitting
            db.add(model(**values))
    for source_blank in db.scalars(select(Blank).where(Blank.order_id == source.id, Blank.deleted_at.is_(None))).all():
        blank_values = {field: getattr(source_blank, field) for field in ("title", "printer_id", "printer_process_id", "paper_id", "material_id", "cutting", "width", "height", "colors_front", "colors_back", "details_per_sheet", "pages_per_sheet", "details_per_blank", "different_details", "comments", "cost")}
        unit_price = 0
        if source_blank.paper_id:
            source_paper = db.get(Paper, source_blank.paper_id)
            if source_paper:
                unit_price = resolve_price(db, "App\\Paper", source_paper.id)["amount"]
        if source_blank.material_id:
            source_material = db.get(Material, source_blank.material_id)
            if source_material:
                unit_price = resolve_price(db, "App\\Material", source_material.id)["amount"]
        blank_values["paper_price"] = unit_price
        clone = Blank(order_id=item.id, **blank_values)
        db.add(clone)
        db.flush()
        image = db.scalar(select(BlankImagesetter).where(BlankImagesetter.blank_id == source_blank.id))
        if image:
            clone_image = BlankImagesetter(blank_id=clone.id, plates=image.plates, fix=image.fix)
            setattr(clone_image, "self", getattr(image, "self", False))
            db.add(clone_image)
        for afterprint in db.scalars(select(BlankAfterprint).where(BlankAfterprint.blank_id == source_blank.id, BlankAfterprint.deleted_at.is_(None))).all():
            db.add(BlankAfterprint(blank_id=clone.id, afterprint_id=afterprint.afterprint_id, active=afterprint.active, parameters=afterprint.parameters, price=afterprint.price))
    db.add(Action(user_id=user.id, module="Заказы", item_id=item.id, comment=f"Заказ скопирован с заказа №{source.id}", url=f"orders/{item.id}"))
    db.commit()
    return {"id": item.id, "location": f"/orders/{item.id}"}


@app.delete("/api/orders/{order_id}", tags=["orders"])
def order_delete(order_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Order, order_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if item is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    if item.deleted_at is not None and user.has_permission("delete_trashed"):
        db.delete(item)
    else:
        item.deleted_at = utc_now()
        db.add(Action(user_id=user.id, module="Заказы", item_id=item.id, comment="Заказ удален", url=f"orders/{item.id}"))
    db.commit()
    return {"status": "ok"}


@app.post("/api/orders/{order_id}/restore", tags=["orders"])
def order_restore(order_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Order, order_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if not user.has_permission("restore_trashed"):
        return JSONResponse({"error": "forbidden"}, status_code=403)
    if item is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    item.deleted_at = None
    db.add(Action(user_id=user.id, module="Заказы", item_id=item.id, comment="Заказ восстановлен", url=f"orders/{item.id}"))
    db.commit()
    return {"status": "ok"}


OPERATION_MODELS = {
    "prepresses": (OrderPrepress, "prepress_id"),
    "compiles": (OrderCompile, "compile_id"),
    "others": (OrderOtherWork, "other_work_id"),
    "redactions": (OrderRedaction, "redaction_id"),
}

OPERATION_REFERENCES = {
    "prepresses": (Prepress, "prepress_id", "design", None),
    "redactions": (Redaction, "redaction_id", "redaction", None),
    "compiles": (Compile, "compile_id", "compile", "production_"),
    "others": (OtherWork, "other_work_id", "other_works", None),
}


@app.post("/api/orders/{order_id}/recalculate", tags=["pricing"])
def order_recalculate(order_id: int, request: Request, db: Session = Depends(get_db)):
    if current_user(request, db) is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    order = db.get(Order, order_id)
    if order is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    errors = calculation_input_errors(db, order)
    if errors:
        db.rollback()
        return JSONResponse({"error": "invalid_calculation_input", "message": "Расчет невозможен: исправьте производственные параметры.", "fields": errors}, status_code=422)
    try:
        return calculate_order(db, order, "RUB")
    except (ValueError, ArithmeticError, KeyError, InvalidOperation) as error:
        db.rollback()
        return JSONResponse({"error": "invalid_calculation_input", "message": "Расчет невозможен: исправьте производственные параметры.", "details": str(error)}, status_code=422)


def operation_reference_choices(operation: str, order_type: str, db: Session) -> list[dict]:
    reference = OPERATION_REFERENCES[operation]
    model, _, _, production_prefix = reference
    query = select(model).where(model.deleted_at.is_(None))
    if production_prefix:
        field = getattr(model, f"{production_prefix}{order_type}", None)
        if field is not None:
            query = query.where(field.is_(True))
    return [{"id": item.id, "title": item.title} for item in db.scalars(query.order_by(model.title)).all()]


@app.get("/api/orders/{order_id}/operations", tags=["orders"])
def order_operations(order_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    order = db.get(Order, order_id)
    if order is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    return {
        "order_id": order_id,
        "permissions": order_capabilities(user, order),
        "choices": {key: operation_reference_choices(key, order.order_type, db) for key in OPERATION_REFERENCES},
        "operations": {
            key: [{"id": item.id, "reference_id": getattr(item, foreign_key), "quantity": str(item.quantity), "fitting": bool(getattr(item, "fitting", False)), "deleted": item.deleted_at is not None, **(serialize_other_work(db, item) if key == 'others' else {})} for item in db.scalars((select(model).where(model.order_id == order_id).order_by(model.id) if user.has_permission("view_trashed") else select(model).where(model.order_id == order_id, model.deleted_at.is_(None)).order_by(model.id))).all()]
            for key, (model, foreign_key) in OPERATION_MODELS.items()
        },
    }


def validate_operation_reference(operation: str, order: Order, related_id, db: Session):
    if operation not in OPERATION_REFERENCES:
        return None
    choices = {item["id"] for item in operation_reference_choices(operation, order.order_type, db)}
    try:
        related_id = int(related_id)
    except (TypeError, ValueError):
        related_id = 0
    if related_id not in choices:
        return JSONResponse({"error": "invalid_reference"}, status_code=422)
    return None


@app.post("/api/orders/{order_id}/{operation}", tags=["orders"])
def operation_create(order_id: int, operation: str, request: Request, payload: dict, db: Session = Depends(get_db)):
    if operation == "recalculate":
        return order_recalculate(order_id, request, db)
    if operation == "blanks":
        return blank_create(order_id, request, payload, db)
    user = current_user(request, db)
    model_info = OPERATION_MODELS.get(operation)
    order = db.get(Order, order_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if model_info is None or order is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    model, foreign_key = model_info
    if operation == 'others':
        return persist_other_work(db, order_id, payload)
    related_id = payload.get(foreign_key)
    if not related_id:
        return JSONResponse({"error": f"{foreign_key} is required"}, status_code=422)
    invalid = validate_operation_reference(operation, order, related_id, db)
    if invalid:
        return invalid
    try:
        raw_quantity = Decimal(str(payload.get("quantity", 1)))
        fractional = model in (OrderPrepress, OrderRedaction)
        if not raw_quantity.is_finite() or raw_quantity < 0 or (fractional and (raw_quantity >= 1000000 or raw_quantity != raw_quantity.quantize(Decimal('0.01')))) or (not fractional and raw_quantity != raw_quantity.to_integral_value()):
            raise ValueError
        quantity = raw_quantity if fractional else int(raw_quantity)
    except (TypeError, ValueError, InvalidOperation):
        return JSONResponse({"error": "invalid_quantity"}, status_code=422)
    values = {"order_id": order_id, foreign_key: int(related_id), "quantity": quantity, "price_id": payload.get("price_id")}
    if model is OrderCompile:
        values["fitting"] = payload.get("fitting")
    item = model(**values)
    db.add(item)
    markup = activate_operation_markup(db, order_id, operation)
    db.commit()
    return {"id": item.id, "status": "ok", "markup": markup}


@app.patch("/api/orders/{order_id}/{operation}/{item_id}", tags=["orders"])
def operation_update(order_id: int, operation: str, item_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    if operation == "blanks":
        return blank_update(order_id, item_id, request, payload, db)
    user = current_user(request, db)
    model_info = OPERATION_MODELS.get(operation)
    order = db.get(Order, order_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if model_info is None or order is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    item = db.get(model_info[0], item_id)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    if operation == 'others':
        return persist_other_work(db, order_id, payload, item)
    if model_info[1] in payload:
        try:
            payload[model_info[1]] = int(payload[model_info[1]])
        except (TypeError, ValueError):
            return JSONResponse({"error": "invalid_reference"}, status_code=422)
        if payload[model_info[1]] != getattr(item, model_info[1]):
            invalid = validate_operation_reference(operation, order, payload[model_info[1]], db)
            if invalid:
                return invalid
    if "quantity" in payload:
        try:
            quantity = Decimal(str(payload['quantity']))
            fractional = model_info[0] in (OrderPrepress, OrderRedaction)
            if not quantity.is_finite() or quantity < 0 or (fractional and (quantity >= 1000000 or quantity != quantity.quantize(Decimal('0.01')))) or (not fractional and quantity != quantity.to_integral_value()):
                raise ValueError
            payload['quantity'] = quantity if fractional else int(quantity)
        except (TypeError, ValueError, InvalidOperation):
            return JSONResponse({"error": "invalid_quantity"}, status_code=422)
    for key in (model_info[1], "quantity", "price_id", "fitting"):
        if key in payload:
            setattr(item, key, payload[key])
    markup = activate_operation_markup(db, order_id, operation)
    db.commit()
    return {"id": item.id, "status": "ok", "markup": markup}


def persist_other_work(db: Session, order_id: int, payload: dict, item=None):
    try:
        item = save_other_work(db, order_id, payload, item)
        markup = activate_operation_markup(db, order_id, 'others')
        db.commit()
        return {'id': item.id, 'status': 'ok', 'markup': markup}
    except (ValueError, InvalidOperation, TypeError) as error:
        db.rollback()
        return JSONResponse({'error': str(error) or 'invalid_other_work'}, status_code=422)


@app.delete("/api/orders/{order_id}/{operation}/{item_id}", tags=["orders"])
def operation_delete(order_id: int, operation: str, item_id: int, request: Request, db: Session = Depends(get_db)):
    if operation == "blanks":
        return blank_delete(order_id, item_id, request, db)
    user = current_user(request, db)
    model_info = OPERATION_MODELS.get(operation)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if model_info is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    item = db.get(model_info[0], item_id)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    if item.deleted_at is not None and user.has_permission("delete_trashed"):
        db.delete(item)
    else:
        item.deleted_at = utc_now()
    db.commit()
    return {"status": "ok"}


@app.post("/api/orders/{order_id}/{operation}/{item_id}/restore", tags=["orders"])
def operation_restore(order_id: int, operation: str, item_id: int, request: Request, db: Session = Depends(get_db)):
    if operation == "blanks":
        return blank_restore(order_id, item_id, request, db)
    user = current_user(request, db)
    model_info = OPERATION_MODELS.get(operation)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if model_info is None or not user.has_permission("restore_trashed"):
        return JSONResponse({"error": "forbidden"}, status_code=403)
    item = db.get(model_info[0], item_id)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    item.deleted_at = None
    db.commit()
    return {"status": "ok"}


@app.get("/api/orders/{order_id}/blanks", tags=["orders"])
def blanks(order_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if db.get(Order, order_id) is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    query = select(Blank).where(Blank.order_id == order_id)
    if not user.has_permission('view_trashed'):
        query = query.where(Blank.deleted_at.is_(None))
    items = db.scalars(query.order_by(Blank.id)).all()
    order = db.get(Order, order_id)
    return {"items": [serialize_blank(item, db) for item in items], "metadata": blank_metadata(db, order.order_type if order else None, preserve_material_ids=[item.material_id for item in items]), "permissions": order_capabilities(user, order), "calculation": "stored_cost"}


@app.post("/api/orders/{order_id}/blanks", tags=["orders"])
def blank_create(order_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    payload = {**payload, **{field: payload.get(field) or None for field in ("printer_id", "printer_process_id", "paper_id", "material_id")}}
    user = current_user(request, db)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    order = db.get(Order, order_id)
    if order is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    try:
        validate_blank_references(db, payload, order.order_type or 'poly')
        payload['afterprints'] = normalize_afterprints(db, payload.get('afterprints', []), order.order_type or 'poly')
    except ValueError as error:
        return JSONResponse({'error': str(error), 'message': str(error)}, status_code=422)
    try:
        payload = normalize_blank_price(db, payload, order.order_type or "poly")
        payload = normalize_blank_production(payload, order.order_type or "poly")
    except ValueError as error:
        return JSONResponse({"error": str(error) if str(error).endswith(('blank_price', 'blank_reference')) else "invalid_blank_production", "message": str(error)}, status_code=422)
    item = Blank(order_id=order_id, title=payload.get("title", "Новая заготовка"), printer_id=payload.get("printer_id") or None, printer_process_id=payload.get("printer_process_id"), paper_id=payload.get("paper_id"), material_id=payload.get("material_id"), cutting=payload.get("cutting", 1), width=payload.get("width", 0), height=payload.get("height", 0), colors_front=payload.get("colors_front", 1), colors_back=payload.get("colors_back", 0), details_per_sheet=payload.get("details_per_sheet"), pages_per_sheet=payload.get("pages_per_sheet"), details_per_blank=payload.get("details_per_blank", 1), different_details=payload.get("different_details", 1), comments=payload.get("comments", ""), paper_price=payload.get("paper_price", 0), cost=payload.get("cost", 0))
    db.add(item)
    db.flush()
    imagesetter = BlankImagesetter(blank_id=item.id, plates=payload.get("plates", 0), fix=bool(payload.get("fix_plates", False)))
    setattr(imagesetter, "self", bool(payload.get("self_print", False)))
    db.add(imagesetter)
    for afterprint in payload.get("afterprints", []):
        db.add(BlankAfterprint(blank_id=item.id, afterprint_id=afterprint.get("id"), active=bool(afterprint.get("active", False)), parameters=afterprint.get("parameters", "")))
    db.add(Action(user_id=user.id, module="Заказы", item_id=order_id, comment=f"Добавлена заготовка: {item.title}", url=f"orders/{order_id}#blanks"))
    db.commit()
    return {"id": item.id, "status": "ok"}


@app.patch("/api/orders/{order_id}/blanks/{blank_id}", tags=["orders"])
def blank_update(order_id: int, blank_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
    payload = {**payload, **{field: payload[field] or None for field in ("printer_id", "printer_process_id", "paper_id", "material_id") if field in payload}}
    user = current_user(request, db)
    item = db.get(Blank, blank_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    order = db.get(Order, order_id)
    try:
        validate_blank_references(db, payload, order.order_type if order else 'poly', item)
        if 'afterprints' in payload:
            payload['afterprints'] = normalize_afterprints(db, payload['afterprints'], order.order_type if order else 'poly', item.id)
        payload = normalize_blank_price(db, payload, order.order_type if order else "poly", item)
    except ValueError as error:
        return JSONResponse({"error": str(error), "message": str(error)}, status_code=422)
    production_fields = ("colors_front", "colors_back", "details_per_sheet", "pages_per_sheet", "details_per_blank", "different_details", "cutting", "width", "height", "plates", "self_print", "fix_plates")
    stored_blank = serialize_blank(item)
    if any(field in payload and not unchanged_historical(payload[field], stored_blank.get(field)) for field in production_fields):
        try:
            afterprints = payload.get('afterprints')
            payload = normalize_blank_production({**serialize_blank(item), **payload}, order.order_type if order else "poly")
            payload.pop('afterprints', None)
            if afterprints is not None:
                payload['afterprints'] = afterprints
        except ValueError as error:
            return JSONResponse({"error": "invalid_blank_production", "message": str(error)}, status_code=422)
    fields = ("title", "printer_id", "printer_process_id", "paper_id", "material_id", "cutting", "width", "height", "colors_front", "colors_back", "details_per_sheet", "pages_per_sheet", "details_per_blank", "different_details", "comments", "paper_price", "cost")
    for field in fields:
        if field in payload:
            setattr(item, field, payload[field])
    image = db.scalar(select(BlankImagesetter).where(BlankImagesetter.blank_id == item.id))
    if image:
        image.plates = payload.get("plates", image.plates)
        image.self = payload.get("self_print", image.self)
        image.fix = payload.get("fix_plates", image.fix)
    for afterprint in payload.get("afterprints", []):
        row = db.scalar(select(BlankAfterprint).where(BlankAfterprint.blank_id == item.id, BlankAfterprint.afterprint_id == afterprint.get("id")))
        if row is None:
            row = BlankAfterprint(blank_id=item.id, afterprint_id=afterprint.get("id"), parameters=afterprint.get("parameters", ""))
            db.add(row)
        row.active = bool(afterprint.get("active", False))
        row.parameters = afterprint.get("parameters", row.parameters or "")
    db.add(Action(user_id=user.id, module="Заказы", item_id=order_id, comment=f"Изменена заготовка: {item.title}", url=f"orders/{order_id}#blanks"))
    db.commit()
    return {"status": "ok"}


@app.get("/api/orders/{order_id}/blanks/{blank_id}", tags=["orders"])
def blank_detail(order_id: int, blank_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Blank, blank_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    order = db.get(Order, order_id)
    return {"item": serialize_blank(item, db), "metadata": blank_metadata(db, order.order_type if order else None, preserve_material_ids=[item.material_id]), "calculation": "stored_cost"}


@app.get("/api/prices/{priceable_type}/{priceable_id}", tags=["pricing"])
def price_lookup(priceable_type: str, priceable_id: int, request: Request, quantity: int = Query(0), price_date: str | None = Query(None), currency: str = Query("RUB"), db: Session = Depends(get_db)):
    if current_user(request, db) is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    effective = __import__("datetime").datetime.strptime(price_date, "%Y-%m-%d").date() if price_date else None
    result = resolve_price(db, priceable_type, priceable_id, quantity, effective, currency)
    result["amount"] = str(result["amount"])
    result["rate"] = str(result["rate"])
    return result


@app.get("/api/pricing/printers/{printer_id}/calculate", tags=["pricing"])
def printer_calculate(printer_id: int, request: Request, printing: int = Query(...), colors_front: int = Query(1), colors_back: int = Query(0), process_id: int | None = Query(None), price_date: str | None = Query(None), currency: str = Query("RUB"), db: Session = Depends(get_db)):
    if current_user(request, db) is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    effective = __import__("datetime").datetime.strptime(price_date, "%Y-%m-%d").date() if price_date else None
    result = calculate_printer(db, printer_id, printing, colors_front, colors_back, effective, process_id, currency)
    result["result"] = str(result["result"])
    for stage in result["details"]["stages"]:
        stage["price"] = str(stage["price"])
        stage["cost"] = str(stage["cost"])
    return result


@app.post("/api/orders/{order_id}/blanks/{blank_id}/recalculate", tags=["pricing"])
def blank_recalculate(order_id: int, blank_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Blank, blank_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    order = db.get(Order, order_id)
    if order is None:
        return JSONResponse({"error": "not_found"}, status_code=404)
    errors = calculation_input_errors(db, order)
    if errors:
        db.rollback()
        return JSONResponse({"error": "invalid_calculation_input", "message": "Расчет невозможен: исправьте производственные параметры.", "fields": errors}, status_code=422)
    try:
        calculated = calculate_blank(db, item, order, "RUB")
    except (ValueError, ArithmeticError, KeyError, InvalidOperation) as error:
        db.rollback()
        return JSONResponse({"error": "invalid_calculation_input", "message": "Расчет невозможен: исправьте производственные параметры.", "details": str(error)}, status_code=422)
    calculated["result"] = str(calculated["result"])
    calculated["cost"] = calculated["result"]
    return calculated


@app.delete("/api/orders/{order_id}/blanks/{blank_id}", tags=["orders"])
def blank_delete(order_id: int, blank_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Blank, blank_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    if item.deleted_at is not None:
        return blank_permanent_delete(order_id, blank_id, request, db)
    item.deleted_at = utc_now()
    db.commit()
    return {"status": "ok"}


@app.delete("/api/orders/{order_id}/blanks/{blank_id}/permanent", tags=["orders"])
def blank_permanent_delete(order_id: int, blank_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Blank, blank_id)
    if user is None or not user.has_permission("delete_trashed"):
        return JSONResponse({"error": "forbidden"}, status_code=403)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    db.query(BlankAfterprint).filter(BlankAfterprint.blank_id == item.id).delete()
    db.query(BlankImagesetter).filter(BlankImagesetter.blank_id == item.id).delete()
    db.delete(item)
    db.commit()
    return {"status": "ok"}


@app.post("/api/orders/{order_id}/blanks/{blank_id}/copy", tags=["orders"])
def blank_copy(order_id: int, blank_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    source = db.get(Blank, blank_id)
    if user is None:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    if source is None or source.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    values = {field: getattr(source, field) for field in ("title", "printer_id", "printer_process_id", "paper_id", "material_id", "cutting", "width", "height", "colors_front", "colors_back", "details_per_sheet", "pages_per_sheet", "details_per_blank", "different_details", "comments", "paper_price", "cost")}
    values["title"] = f"{source.title} (копия)"
    clone = Blank(order_id=order_id, **values)
    db.add(clone)
    db.flush()
    image = db.scalar(select(BlankImagesetter).where(BlankImagesetter.blank_id == source.id))
    if image:
        clone_image = BlankImagesetter(blank_id=clone.id, plates=image.plates, fix=image.fix)
        setattr(clone_image, "self", getattr(image, "self", False))
        db.add(clone_image)
    for row in db.scalars(select(BlankAfterprint).where(BlankAfterprint.blank_id == source.id, BlankAfterprint.deleted_at.is_(None))).all():
        db.add(BlankAfterprint(blank_id=clone.id, afterprint_id=row.afterprint_id, active=row.active, parameters=row.parameters, price=row.price))
    db.commit()
    return {"id": clone.id, "status": "ok"}


@app.post("/api/orders/{order_id}/blanks/{blank_id}/restore", tags=["orders"])
def blank_restore(order_id: int, blank_id: int, request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    item = db.get(Blank, blank_id)
    if user is None or not user.has_permission("restore_trashed"):
        return JSONResponse({"error": "forbidden"}, status_code=403)
    if item is None or item.order_id != order_id:
        return JSONResponse({"error": "not_found"}, status_code=404)
    item.deleted_at = None
    db.commit()
    return {"status": "ok"}


# Resolve the user through this module at request time so dependency overrides
# and the existing session authentication contract work for reference routes.
from app.administration.permissions import register_permission_routes
register_permission_routes(app, lambda request, db: current_user(request, db))
from app.production.reference_dictionaries import register_reference_routes
register_reference_routes(app, lambda request, db: current_user(request, db))
from app.production.reference_printers import register_printer_routes
from app.production.printer_children import register_printer_child_routes
register_printer_child_routes(app, lambda request, db: current_user(request, db))
register_printer_routes(app, lambda request, db: current_user(request, db))
from app.production.reference_inventory import register_inventory_routes
from app.production.reference_afterprints import register_afterprint_routes
register_afterprint_routes(app, lambda request, db: current_user(request, db))
from app.orders.reference_compiles import register_compile_routes
register_compile_routes(app, lambda request, db: current_user(request, db))
from app.orders.reference_works import register_work_routes
register_work_routes(app, lambda request, db: current_user(request, db))
from app.orders.reference_customers import register_customer_routes
register_customer_routes(app, lambda request, db: current_user(request, db))
from app.administration.reference_users import register_user_reference_routes
register_user_reference_routes(app, lambda request, db: current_user(request, db))
from app.accounting.accounting_payers import register_payer_routes
register_payer_routes(app, lambda request, db: current_user(request, db))
from app.accounting.accounting_bills import register_bill_routes
register_bill_routes(app, lambda request, db: current_user(request, db))
from app.accounting.accounting_payments import register_payment_routes
register_payment_routes(app, lambda request, db: current_user(request, db))
from app.shared.reports import register_report_routes
register_report_routes(app, lambda request, db: current_user(request, db))
register_payroll_routes(app, lambda request, db: current_user(request, db))
register_inventory_routes(app, lambda request, db: current_user(request, db))
