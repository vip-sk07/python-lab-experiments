def student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    marks = []
    print("Enter marks for 5 subjects:")
    for i in range(5):
        mark = float(input(f"Subject {i + 1}: "))
        marks.append(mark)
    return {"name": name, "age": age, "marks": marks}

def calculate_total_average(student_dict):
    total = sum(student_dict["marks"])
    average = total / len(student_dict["marks"])
    student_dict["total"] = total
    student_dict["average"] = average

def display_students(students):
    print("\nStudent Details (Total and Average Marks):")
    for s in students:
        print(f"Name: {s['name']}, Total Marks: {s['total']:.2f}, Average Marks: {s['average']:.2f}")

students_list = []
for _ in range(10):
    stu = student()
    calculate_total_average(stu)
    students_list.append(stu)
display_students(students_list)
