students = {"John": 70, "Kelvin": 85, "Mercy": 60}

average = sum(students.values()) / len(students)

top_name = max(students, key=students.get)
top_score = students[top_name]

print(f"Average Score: {average:.2f}")
print(f"Top Student: {top_name.upper()} ({top_score})")