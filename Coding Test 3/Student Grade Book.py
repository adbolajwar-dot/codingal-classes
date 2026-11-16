students = {
    "Alice": {"Math": 90, "Science": 85, "English": 88},
    "Bob": {"Math": 75, "Science": 80, "English": 78},
    "Charlie": {"Math": 95, "Science": 92, "English": 89},
    "Megan": {"Math": 88, "Science": 90, "English": 85},
    "David": {"Math": 70, "Science": 75, "English": 80}
}

total = 0

for name, score in students.items():
  total += sum(score.values())

average = total / len(students)
print("Class Average: ", average)

highest_student = max(students, key=lambda name: sum(students[name].values()))
lowest_student = min(students, key=lambda name: sum(students[name].values()))
print("Highest Student: ", highest_student, "with scores:", students[highest_student])
print("Lowest Student: ", lowest_student, "with scores:", students[lowest_student])

search = input("Enter a students name: ")

score = students.get(search)

if score is not None:
    print(search, "has a score of", score)
else:
    print("Student not found.")


    

