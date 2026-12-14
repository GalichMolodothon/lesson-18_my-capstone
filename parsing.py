"""Частина 2. Розбір і перевірка даних на межі системи.

Мета модуля
-----------
Зовнішні дані приходять як текст і можуть бути неправильними. Завдання
парсера — не пропустити такий текст у внутрішню частину програми. Після
успішного виклику інші модулі повинні отримати повністю валідний ``Order``
або ``Delivery`` і мати змогу довіряти типам їхніх полів.

Спільний алгоритм для парсерів
-----------------------------
1. Перевірити структуру та кількість полів.
2. Перетворити текстові значення на потрібні типи.
3. Перевірити смислові обмеження предметної області.
4. Створити модель лише після успішного завершення всіх перевірок.
5. Для неправильного вводу підняти ``ValueError`` із поясненням.

Не перехоплюйте помилку лише для того, щоб її приховати, і не повертайте
``None`` замість ``ValueError``. Не додавайте моделі до списків — зміною
стану займається ``commands.py``.

Залежності: ``models.py`` та ``datetime``.
Критерій готовності: ``python check.py 2``.
"""
from datetime import datetime

from models import Delivery, Order


def parse_order(line, order_id):
    fields = line.split(";")
    if len(fields) != 4:
        raise ValueError(f"Expected 4 fields, got {len(fields)}")
    time_text, bill_text, tip_text, size_text = fields
    timestamp = datetime.strptime(time_text, "%Y-%m-%d %H:%M")

    try:
        bill, tip, size = float(bill_text), float(tip_text), int(size_text)
    except ValueError:
        raise ValueError(f"Expected float/int value, got bill: {bill_text}, tip: {tip_text}, size: {size_text}")
    if bill <= 0:
        raise ValueError(f"Bill must be positive, got {bill}")
    if tip < 0:
        raise ValueError(f"Tip must be positive, got {tip}")
    if size < 1:
        raise ValueError(f"No guest in the check, got {size}")

    return Order(
        id = order_id,
        bill = bill,
        tip = tip,
        guests = size,
        time = timestamp
    )

def parse_delivery(fields):
    if len(fields) != 4:
        raise ValueError(f"Expected 4 fields, got {len(fields)}")

    order_id, district, fare, driver = [data.strip() for data in fields]

    if not order_id.isdigit() or (not fare.isdigit()):
        raise ValueError(f"Expected integer value, got {order_id} or {fare}")

    order_id, fare = int(order_id), int(fare)
    if not fare > 0:
        raise ValueError(f"Expected positive float value, got {fare}")
    if not district or (not driver):
        raise ValueError(f"Expected string value, got {district} or {driver}")

    return Delivery(
        order_id = order_id,
        district = district,
        fare = fare,
        driver = driver
    )
