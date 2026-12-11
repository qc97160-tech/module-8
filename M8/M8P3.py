total_bonus = 0

file = open("employees.txt", "r")

for line in file:
    last_name = line.strip()
    salary = float(file.readline())

    if salary >= 100000:
        rate = 0.20
    elif salary >= 50000:
        rate = 0.15
    else:
        rate = 0.10

    bonus = salary * rate
    total_bonus = total_bonus + bonus

    print(f"Last name: {last_name}")
    print(f"Salary: ${salary:,.2f}")
    print(f"Bonus: ${bonus:,.2f}")
    print()

file.close()

print(f"Sum of all bonuses: ${total_bonus:,.2f}")
