"""Частина 5. Індекси, агрегування та пошук у доставках.

Мета модуля
-----------
Навчитися обирати структуру даних під операцію. Один і той самий список
``Delivery`` у різних задачах перетворюється на:

- словник за номером замовлення для швидкого пошуку;
- лічильник районів для рейтингу;
- словник побачених тарифів для алгоритму Two Sum.

Усі функції модуля чисті: не змінюють ``deliveries`` і нічого не друкують.
Орієнтир для кожної задачі — лінійний час ``O(n)``, а не вкладені цикли.

Залежність: ``collections.Counter`` і поля моделі ``Delivery``.
Критерій готовності: ``python check.py 5``.
"""
from collections import Counter

def delivery_index(deliveries):
    return {
        delivery.order_id: delivery for delivery in deliveries
    }


def top_districts(deliveries, k=3):
    return Counter(delivery.district for delivery in deliveries).most_common(k)


def voucher_pair(deliveries, amount):
    seen = {}
    for delivery in deliveries:
        need = amount - delivery.fare
        if need in seen:
            return seen[need], delivery.order_id
        seen[delivery.fare] = delivery.order_id
    return None
