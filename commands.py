"""Частина 6. Прикладний шар: команди системи «Смачно + Таксі».

Роль модуля
-----------
Цей модуль з'єднує вже готові правила, парсери й аналітичні функції у
завершені сценарії користувача. Він відповідає на запитання «що має
статися після команди?», але делегує спеціалізовану роботу нижнім шарам.

Контракт команд
---------------
Кожна команда:

1. отримує поточні ``orders`` і ``deliveries`` та власні аргументи;
2. викликає готові функції з ``parsing``, ``rules``, ``cafe`` або ``taxi``;
3. перевіряє міжмодельні інваріанти, якщо вони стосуються сценарію;
4. змінює список на місці лише для команди запису;
5. повертає готовий рядок для людини;
6. піднімає ``ValueError`` із поясненням для неправильного запиту.

Межа відповідальності
---------------------
Тут не можна читати ``sys.argv``, відкривати ``data.json`` або викликати
``print``. Це робить ``app.py``. Тут також не потрібно дублювати алгоритми
нижніх модулів — їх потрібно компонувати.

Порядок реалізації: ``next_id`` → ``add_order`` → ``import_kasa`` →
``add_delivery`` → ``find_order`` → ``report`` → ``voucher``.

Залежності: частини 1, 2, 4 і 5.
Критерій готовності: ``python check.py 6``, потім ``python check.py all``.
"""
from cafe import cafe_stats
from parsing import parse_delivery, parse_order
from rules import day_name, meal_type
from taxi import delivery_index, top_districts, voucher_pair


def next_id(orders):
    return max((order.id for order in orders), default = 0) + 1


def add_order(orders, deliveries, line):
    order = parse_order(line, next_id(orders))
    orders.append(order)

    return f"Замовлення №{order.id}: {day_name(order.time)}, {meal_type(order.time.hour)}, {order.bill:.2f} грн"


def import_kasa(orders, deliveries, lines):
    added = 0
    errors = []
    for number, line in enumerate(lines, start=1):
        try:
            orders.append(parse_order(line, next_id(orders)))
            added += 1
        except ValueError as error:
            errors.append(f"  рядок {number}: {error}")
    return "\n".join([f"Імпортовано: {added}, пропущено: {len(errors)}"] + errors)


def add_delivery(orders, deliveries, fields):
    delivery = parse_delivery(fields)
    exist_order_ids = {order.id for order in orders}
    if delivery.order_id not in exist_order_ids:
        raise ValueError(f"замовлення №{delivery.order_id} немає")
    if delivery.order_id in delivery_index(deliveries):
        raise ValueError(f"замовлення №{delivery.order_id} вже має доставку")
    deliveries.append(delivery)

    return f"Доставка №{delivery.order_id}: {delivery.district}, {delivery.fare} грн, водій {delivery.driver}"


def find_order(orders, deliveries, order_id):
    by_id = {order.id: order for order in orders}
    if order_id not in by_id:
        raise ValueError(f"замовлення №{order_id} немає")
    order = by_id[order_id]
    delivery = delivery_index(deliveries).get(order_id)
    where = f"{delivery.district} ({delivery.fare} грн)" if delivery else "немає"

    return f"№{order.id} {order.time:%Y-%m-%d %H:%M}, {order.bill:.2f} грн, гостей: {order.guests}, доставка: {where}"


def report(orders, deliveries):
    stats = cafe_stats(orders)
    taxi_total = sum(delivery.fare for delivery in deliveries)
    districts = ", ".join(f"{name} {count}" for name, count in top_districts(deliveries))
    return "\n".join([
        f"Замовлень: {stats['orders']}, з доставкою: {len(deliveries)}",
        f"Кафе: {stats['revenue']:.2f} грн, середній чек {stats['average']:.2f} грн, найкращий день: {stats['best_day'] or '—'}",
        f"Таксі: {taxi_total} грн за доставки",
        f"Райони: {districts or '—'}",
        f"Разом: {stats['revenue'] + taxi_total:.2f} грн",
    ])


def voucher(orders, deliveries, amount):
    pair = voucher_pair(deliveries, amount)
    if pair is None:
        return f"Ваучер {amount} грн: такої пари немає"
    return f"Ваучер {amount} грн: доставки замовлень №{pair[0]} і №{pair[1]}"