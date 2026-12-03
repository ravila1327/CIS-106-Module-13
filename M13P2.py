def class_averages(students):
    averages = []

    for i in range(3):
        total = 0

        for grades in students.values():
            total = total + grades[i]

        averages.append(total / len(students))

    return averages


students = {
    "John": [90, 85, 92],
    "Sarah": [85, 88, 90],
    "Mike": [78, 80, 82],
    "Emily": [95, 98, 94],
    "David": [82, 85, 88]
}

print(f"{'Student':<15}{'Average':>10}")

for name, grades in students.items():
    average = sum(grades) / len(grades)
    print(f"{name:<15}{average:>10.2f}")

averages = class_averages(students)

print("\nClass Averages")

for i in range(3):
    print(f"Grade {i + 1}: {averages[i]:.2f}")
