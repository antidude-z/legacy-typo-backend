"""Controlled payment-report text; archived bank details are not current defaults."""

PAYMENT_FIELDS = {
    "organization": "Организация",
    "beneficiary": "Получатель / плательщик",
    "personal_account": "Лицевой счет",
    "inn": "ИНН",
    "kpp": "КПП",
    "bank": "Банк",
    "bik": "БИК",
    "unified_treasury_account": "Единый казначейский счет",
    "treasury_account": "Казначейский счет",
    "address": "Адрес",
}
PAYMENT_PARTIES = {"recipient": "Исполнитель / получатель", "payer": "Заказчик / плательщик"}
PAYMENT_ALIASES = {
    f"{party}_{field}": f"{party_title}: {label}"
    for party, party_title in PAYMENT_PARTIES.items()
    for field, label in PAYMENT_FIELDS.items()
}


def payment_settings(params):
    return {alias: params.get(alias, {}).get("value", "") for alias in PAYMENT_ALIASES}