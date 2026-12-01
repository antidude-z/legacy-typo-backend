"""Read-only duplicate payroll-claim inventory; never reconciles paid snapshots."""
import json

from sqlalchemy.orm import Session

from app.infrastructure.db import engine
from app.accounting.payroll_safety import duplicate_claims


def main():
    try:
        with Session(engine) as db:
            print(json.dumps({'duplicates': duplicate_claims(db)}, indent=2))
    finally:
        engine.dispose()


if __name__ == '__main__':
    main()
