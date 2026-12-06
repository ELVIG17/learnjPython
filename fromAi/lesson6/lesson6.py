"""Демонстрация операторов и функции input()."""

# Запрашиваем количество задач и время у пользователя
total_tasks: int = int(input("Сколько задач нужно сделать? "))
tasks_per_hour: int = int(input("Сколько задач вы делаете в час? "))

# Считаем полные часы и остаток задач
full_hours: int = total_tasks // tasks_per_hour
remaining_tasks: int = total_tasks % tasks_per_hour

# Проверяем условие через логический оператор and
is_hard_day: bool = full_hours >= 8 and remaining_tasks > 0

print("\n--- Результаты расчета ---")
print(f"Полных часов работы: {full_hours}")
print(f"Останется доделать задач: {remaining_tasks}")

# Фишка f-строк: знак '=' внутри скобок выводит и имя переменной, и её значение!
print(f"Тяжелый ли день? {is_hard_day=}")