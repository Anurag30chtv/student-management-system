from abc import ABC, abstractmethod

# ============================== Abstract Base Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display(self):
        pass


# ============================== Student Class
class Student(Person):
    def __init__(self, name, age, student_id, marks):
        super().__init__(name, age)
        self.student_id = student_id
        self.marks = marks

    def display(self):
        print(f"Student ID : {self.student_id}")
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Marks      : {self.marks}")


# ============================== Teacher Class
class Teacher(Person):
    def __init__(self, name, age, subject, salary):
        super().__init__(name, age)
        self.subject = subject
        self.salary = salary

    def display(self):
        print(f"Name    : {self.name}")
        print(f"Age     : {self.age}")
        print(f"Subject : {self.subject}")
        print(f"Salary  : {self.salary}")


# ============================== Management System
class ManagementSystem:
    def __init__(self):
        self.people = []

    # ---------- Add Student ----------
    def add_student(self):
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        student_id = input("Enter student ID: ")
        marks = int(input("Enter marks: "))

        student = Student(name, age, student_id, marks)
        self.people.append(student)

        print("✅ Student added successfully!\n")

    # ---------- Add Teacher ----------
    def add_teacher(self):
        name = input("Enter teacher name: ")
        age = int(input("Enter age: "))
        subject = input("Enter subject: ")
        salary = int(input("Enter salary: "))

        teacher = Teacher(name, age, subject, salary)
        self.people.append(teacher)

        print("✅ Teacher added successfully!\n")

    # ---------- Find Student (Helper Function) ----------
    def find_student(self, student_id):
        for person in self.people:
            if isinstance(person, Student) and person.student_id == student_id:
                return person
        return None

    # ---------- Search Student ----------
    def search_student(self):
        student_id = input("Enter student ID to search: ")

        student = self.find_student(student_id)

        if student:
            print("\n🔍 Student Found:")
            student.display()
        else:
            print("❌ Student not found.\n")

    # ---------- Delete Student ----------
    def delete_student(self):
        student_id = input("Enter student ID to delete: ")

        student = self.find_student(student_id)

        if student:
            self.people.remove(student)
            print("✅ Student deleted successfully!\n")
        else:
            print("❌ Student not found.\n")

    # ---------- Show Top Student ----------
    def show_top_student(self):
        students = [p for p in self.people if isinstance(p, Student)]

        if not students:
            print("No students available.\n")
            return

        top_student = max(students, key=lambda s: s.marks)

        print("\n🏆 Top Student:")
        top_student.display()

    # ---------- Display All ----------
    def display_all(self):
        if not self.people:
            print("No records found.\n")
            return

        print("\n📋 All Records:")
        for person in self.people:
            print("\n-------------------")
            person.display()


# ============================== Main Menu
def main():
    system = ManagementSystem()

    while True:
        print("\n===== MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Add Teacher")
        print("3. Display All Records")
        print("4. Search Student")
        print("5. Delete Student")
        print("6. Show Top Student")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            system.add_student()

        elif choice == '2':
            system.add_teacher()

        elif choice == '3':
            system.display_all()

        elif choice == '4':
            system.search_student()

        elif choice == '5':
            system.delete_student()

        elif choice == '6':
            system.show_top_student()

        elif choice == '7':
            print("👋 Exiting program...")
            break

        else:
            print("❌ Invalid choice. Please try again.\n")


# ============================== Run Program
if __name__ == "__main__":
    main()