class Student:
    def __init__(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course

    def display(self):
        return f"ID: {self.student_id}, Name: {self.name}, Course: {self.course}"


def add_student(students):
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    student = Student(student_id, name, course)
    students.append(student)

    print("✅ Student added successfully!")


def view_students(students):
    if not students:
        print("⚠️ No students available")
    else:
        print("\n📋 Student List:")
        for student in students:
            print(student.display())


def main():
    students = []

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            print("👋 Exiting program. Bye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
