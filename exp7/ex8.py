import pickle

def create_student_file():
    student_records = [
        (101, "karan", 92.5),
        (102, "arun", 71.0),
        (103, "navis", 88.3),
        (104, "gokhul", 65.8),
        (105, "priyan", 79.1),
        (106, "hardeep", 95.0),
        (107, "abhash", 75.0)
    ]

    try:
        with open("Student.dat", "wb") as file:
            pickle.dump(student_records, file)
        print("Sample file 'STUDENT.DAT' created successfully.")
    except IOError as e:
        print(f"Error creating file: {e}")

def countrec():
    count_above_75 = 0
    students_above_75 = []

    try:
        with open("Student.dat", "rb") as file:
            records = pickle.load(file)

            for admission_number, name, percentage in records:
                if percentage > 75:
                    count_above_75 += 1
                    students_above_75.append((admission_number, name, percentage))

        if count_above_75 > 0:
            print("\nStudents with percentage above 75:")
            for ad_num, name, perc in students_above_75:
                print(f"Admission Number: {ad_num}, Name: {name}, Percentage: {perc}")
        else:
            print("\nNo students scored above 75%.")

        print(f"\nNumber of students scoring above 75%: {count_above_75}")

    except FileNotFoundError:
        print("Error: The file 'STUDENT.DAT' was not found.")
    except (IOError, pickle.UnpicklingError) as e:
        print(f"Error reading file: {e}")

if __name__ == "__main__":
    create_student_file()
    countrec()