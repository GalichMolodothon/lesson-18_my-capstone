"""Частина 4. Агрегація замовлень і статистика кафе.

Мета модуля
-----------
Перетворити список окремих замовлень на компактний набір показників для
звіту. Тут поєднуються цикли, словники, генераторні вирази, ``Counter`` і
чисті правила з ``rules.py``.

Залежності
----------
- ``models.DAYS`` задає стабільний порядок днів тижня;
- ``rules.day_name`` класифікує дату;
- ``rules.meal_type`` класифікує годину;
- ``collections.Counter`` рахує категорії.

Задача студента
---------------
Реалізувати одну чисту функцію ``cafe_stats``. Вона не повинна змінювати
список замовлень, друкувати або форматувати повний консольний звіт.

Критерій готовності: ``python check.py 4``.
"""
from collections import Counter

from models import DAYS
from rules import day_name, meal_type


def cafe_stats(orders):
    revenue_by_day = {}
    for order in orders:
        day = day_name(order.time)
        revenue_by_day[day] = revenue_by_day.get(day, 0) + order.bill

    revenue = sum(order.bill for order in orders)
    best_day = None
    for day in DAYS:
        if day in revenue_by_day and (best_day is None or revenue_by_day[day] > revenue_by_day[best_day]):
            best_day = day
    by_meal = dict(Counter(meal_type(order.time.hour) for order in orders).most_common())

    return {
        "orders": len(orders),
        "revenue": round(revenue, 2),
        "average": round(revenue / len(orders), 2) if orders else 0.0,
        "best_day": best_day,
        "by_meal": by_meal
    }