first_number: float = float(input("введите первое число: "))
second_number: float = float(input("введите второе число: "))

sum_numbers: float = first_number + second_number
minus_numbers: float = first_number - second_number
multiplication_numbers: float = first_number * second_number
default_division_numbers: float = first_number / second_number
whole_division_numbers: int = first_number // second_number
degree_numbers: float = first_number ** second_number

print(f"сумма: {sum_numbers}\n"
f"разность : {minus_numbers}\n"
f"умножение: {multiplication_numbers}\n"
f"обычное деление: {default_division_numbers}\n"
f"целочисленное деление: {whole_division_numbers}\n"
f"возведение в степень: {degree_numbers}")

print("popopopop")
