total_tuition = 0
count = 0

file = open("students.txt", "r")

for line in file:
    last_name = line.strip()
    district = file.readline().strip().upper()
    credits = int(file.readline())

    if district == "I":
        cost = 250
    else:
        cost = 500

    tuition = credits * cost
    total_tuition = total_tuition + tuition
    count = count + 1

    print(f"Last name: {last_name}")
    print(f"Credits taken: {credits}")
    print(f"Tuition owed: ${tuition:,.2f}")
    print()

file.close()

print(f"Sum of all tuition owed: ${total_tuition:,.2f}")
print(f"Number of students: {count}")
