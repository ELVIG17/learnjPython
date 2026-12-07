user_role = input("Ваша роль (admin, editor, user): ")
experience_years = int(input("Стаж в годах: "))

if not user_role:
    print("Ошибка: роль не может быть пустой!")
elif experience_years >= 5:
    grade = "Senior"
elif experience_years >= 2:
    grade = "Middle"
else:
    grade = "Junior"

bonus = 50000 if grade == "Senior" else 10000

match user_role:
    case "admin" | "superadmin":
        access_level = "Полный доступ ко всем системам"
    case "editor":
        access_level = "Доступ к редактированию контента"
    case "user":
        access_level = "Доступ только для чтения"
    case _:
        access_level = "Гостевой доступ"

print(f"Грейд: {grade} | Бонус: {bonus} руб.")
print(f"Права: {access_level}")