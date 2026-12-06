"""
Модуль для проверки базового синтаксиса Python.
Демонстрирует работу отступов и стандарта PEP 8.
"""

# Константа пишется КАПСОМ
MIN_EXPERIENCE_YEARS = 2

# Переменные пишутся в стиле snake_case
candidate_name = "Алексей"
js_experience = 3

# Условная конструкция с двоеточием и отступами
if js_experience >= MIN_EXPERIENCE_YEARS:
    print(f"Кандидат {candidate_name} отлично знает базу!")
    print("Изучение Python пойдет в два раза быстрее.")

print("Проверка завершена.")