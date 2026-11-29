# sessions.py — модуль сеансов


def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def ask_id(text):
    value = input(text).strip()
    if not value.isdigit():
        print("Ошибка: ID должен быть целым положительным числом.")
        return None
    return int(value)