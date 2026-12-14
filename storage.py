"""Частина 3. Збереження та відновлення стану системи у JSON.

Мета модуля
-----------
Списки ``Order`` і ``Delivery`` живуть лише в пам'яті процесу Python.
Цей модуль переносить їх у файл ``data.json`` і відновлює під час
наступного запуску програми.

Межа відповідальності
---------------------
``storage.py`` знає формат JSON і спосіб серіалізації ``datetime``, але не
знає нічого про команди користувача, звіти або бізнес-правила кафе.

Головна властивість — round trip::

    original_state == load_state(path)  # після save_state(path, ...)

Задачі студента
---------------
1. Перетворити моделі на JSON-сумісні словники.
2. Записати обидві колекції в один кореневий об'єкт.
3. Відновити правильні типи, включно з ``datetime``.
4. Коректно обробити перший запуск і пошкоджений JSON.

Залежності: ``json``, ``datetime`` і ``models.py``.
Критерій готовності: ``python check.py 3``.
"""
import json
from datetime import datetime

from models import Delivery, Order


def save_state(path, orders, deliveries):
    data = {
        "orders": [
            {
                "id": order.id,
                "time": order.time.isoformat(),
                "bill": order.bill,
                "tip": order.tip,
                "guests": order.guests
            } for order in orders
        ],
        "deliveries": [
            {
                "order_id": delivery.order_id,
                "district": delivery.district,
                "fare": delivery.fare,
                "driver": delivery.driver
            } for delivery in deliveries
        ]
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def load_state(path):
    try:
        with open(path, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return [], []
    except json.JSONDecodeError as error:
        raise ValueError(f"файл даних пошкоджено: {error}")

    orders = [
        Order(
            id = item["id"],
            time = datetime.fromisoformat(item["time"]),
            bill = item["bill"],
            tip = item["tip"],
            guests = item["guests"]
        ) for item in data["orders"]
    ]
    deliveries = [
        Delivery(
            order_id = item["order_id"],
            district = item["district"],
            fare = item["fare"],
            driver = item["driver"]
        ) for item in data["deliveries"]
    ]

    return orders, deliveries