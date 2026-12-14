"""Частина 1. Правила кафе (урок 13)."""
from models import DAYS

LUNCH_HOURS = range(11, 16)
DINNER_HOURS = range(17, 24)

def meal_type(hour):
    if hour in LUNCH_HOURS:
        return "обід"
    if hour in DINNER_HOURS:
        return "вечеря"

    return "інше"


def day_name(time):
    return DAYS[time.weekday()]
