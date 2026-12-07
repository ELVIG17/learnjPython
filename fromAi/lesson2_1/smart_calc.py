first_number = float(input("Введите первое число:"))
second_number = float(input("Введите второе число:"))
operation_sign = str(input("Введите знак операции:"))

if operation_sign == "+":
    print(f"Результат: {first_number + second_number}")
elif operation_sign == "-":
    print(f"Результат: {first_number - second_number}")
elif operation_sign == "*":
    print(f"Результат: {first_number * second_number}")
elif operation_sign == "/":
    if second_number == 0:
        print("Ошибка деление на ноль")
    else:
        print(f"Результат: {first_number / second_number}")
else:
    print("Неизвестная операция")