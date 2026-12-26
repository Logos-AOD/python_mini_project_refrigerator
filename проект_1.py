import datetime
from decimal import Decimal

# продукты
goods = {
    'Пельмени Универсальные': [
        {
            'amount': Decimal('0.5'),
            'expiration_date': datetime.date(2026, 11, 17)
        },
        {
            'amount': Decimal('2'),
            'expiration_date': datetime.date(2026, 11, 18)
        }
    ],
    'Вода': [{'amount': Decimal('1.5'), 'expiration_date': None}],
    'Молоко': [
        {
            'amount': Decimal('1'),
            'expiration_date': datetime.date(2026, 11, 18)
        },
        {
            'amount': Decimal('2'),
            'expiration_date': datetime.date(2026, 11, 19)
        }
    ],
    'Хлеб': [
        {
            'amount': Decimal('1'),
            'expiration_date': datetime.date(2026, 11, 20)
        }
    ]
}


# формат даты
DATE_FORMAT = '%Y-%m-%d'


# добавление продуктов
def add(
        items: dict,
        title: str,
        amount: Decimal,
        expiration_date=None) -> None:
    if expiration_date:
        expiration_date = datetime.datetime.strptime(
            expiration_date,
            DATE_FORMAT
        ).date()
    batch = {'amount': amount, 'expiration_date': expiration_date}
    items.setdefault(title, []).append(batch)


# добавление продуктов по заметке
def add_by_note(items: dict, note: str) -> None:
    parts = note.split()
    if '-' in parts[-1]:
        expiration_date = parts[-1]
        parts = parts[:-1]
    else:
        expiration_date = None
    amount = Decimal(float(parts[-1]))
    parts = parts[:-1]
    title = ' '.join(parts)
    add(items, title, amount, expiration_date)


# ищем продукты
def find(items: dict, needle: str) -> list[str]:
    return [title for title in items.keys() if needle.lower() in title.lower()]


# количество продуктов
def amount(items: dict, needle: str) -> Decimal:
    found = find(items, needle)
    return sum(
        (batch['amount'] for title in found for batch in items[title]),
        Decimal('0')
    )


# просроченные продукты
def expire(items: dict, in_advance_days=0) -> list[tuple[str, Decimal]]:
    d_now = datetime.date.today()
    d_advance = d_now + datetime.timedelta(days=in_advance_days)
    result = []
    for title, batches in items.items():
        total = sum(
            [
                batch['amount']
                for batch in batches
                if batch['expiration_date']
                and batch['expiration_date'] <= d_advance
            ]
            )
        if total > 0:
            result.append((title, total))
    return result
