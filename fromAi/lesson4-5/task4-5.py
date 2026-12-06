raw_age = "25"
raw_salary = "120000.50"

user_age: int = int(raw_age)
user_salary: float = float(raw_salary)

is_employed: bool = True
fired_date = None

result = user_age + 5 

print(f"Возраст польователя {user_age}\n"
f"возраст через 5 лет {result}\n"
f"Зарплата {user_salary}")