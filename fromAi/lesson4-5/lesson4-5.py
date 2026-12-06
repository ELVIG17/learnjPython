"""Разбор базовых типов данных и аннотаций типов."""

# 1. Объявляем переменные с аннотациями типов (Type Hints)
product_title: str = "Ноутбук"
price: int = 75_000
tax_rate: float = 0.13
in_stock: bool = True
discount_code: None = None

# 2. Проблема из мира JS: строка с числом из внешнего источника
delivery_cost_str: str = "500"

# 3. Явно преобразуем строку в int, чтобы сложить с ценой
total_price: int = price + int(delivery_cost_str)

# 4. Выводим результат и проверяем типы через type()
print(f"Товар: {product_title}, Итоговая цена: {total_price} руб.")
print(f"В наличии: {in_stock}, Промокод: {discount_code}")
print(f"Тип переменной price: {type(price)}")
print(f"Тип переменной tax_rate: {type(tax_rate)}")