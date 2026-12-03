students = {
    "John": 90,
    "Sarah": 85,
    "Mike": 78,
    "Emily": 95,
    "David": 82
}

average = sum(students.values()) / len(students)

print(f"{'Student':<15}{'Grade':>10}")

for name, grade in students.items():
    print(f"{name:<15}{grade:>10}")

print(f"{'Class Average':<15}{average:>10.2f}")
