class Course:
    def __init__(self, title, instructor, duration):
        self.title = title
        self.instructor = instructor
        self.duration = duration

    def show(self):
        print(f"Title: {self.title}, Instructor: {self.instructor}, Duration: {self.duration} hrs")


class Technical(Course):
    def __init__(self, title, instructor, duration, language):
        super().__init__(title, instructor, duration)
        self.language = language

    def show(self):
        super().show()
        print(f"Category: Technical | Language: {self.language}")


class NonTechnical(Course):
    def __init__(self, title, instructor, duration, topic):
        super().__init__(title, instructor, duration)
        self.topic = topic

    def show(self):
        super().show()
        print(f"Category: Non-Technical | Topic: {self.topic}")


# --- Main ---
courses = []

while True:
    print("\n--- Course Menu ---")
    print("1. Add Technical Course")
    print("2. Add Non-Technical Course")
    print("3. Show All Courses")
    print("4. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        t = input("Course Title: ")
        i = input("Instructor: ")
        d = input("Duration (hrs): ")
        l = input("Programming Language: ")
        courses.append(Technical(t, i, d, l))
        print("✅ Technical course added!")

    elif ch == '2':
        t = input("Course Title: ")
        i = input("Instructor: ")
        d = input("Duration (hrs): ")
        topic = input("Topic: ")
        courses.append(NonTechnical(t, i, d, topic))
        print("✅ Non-Technical course added!")

    elif ch == '3':
        if not courses:
            print("No courses yet.")
        else:
            for c in courses:
                c.show()
                print("-" * 25)

    elif ch == '4':
        print("👋 Exiting system. Goodbye!")
        break

    else:
        print("❌ Invalid choice, try again!")
