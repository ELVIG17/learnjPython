for i in range(1,31):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 3 == 0:
        print("Fizz")

    else:
        print(i)


number = float(input("number: "))

for i in range(1, 11):
    result = number * i
    print(f"{number} * {i} = {result}")


for n in range(2, 51):
    for divider in range(2, n):
        if n % divider == 0:
            break
        # если n делится на divider без остатка: break
        ...
    else:
        print(n)