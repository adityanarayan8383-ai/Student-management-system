class Student:
    def __init__(self, name, age, roll_id, marks):
        self.name = name
        self.age = age
        self.roll_id = roll_id
        self.marks = marks

    def display(self):
        print("Name :", self.name)
        print("Age :", self.age)
        print("Roll ID :", self.roll_id)
        print("Marks :", self.marks)


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        roll_id = int(input("Enter Roll ID: "))
        marks = float(input("Enter Marks: "))

        student = Student(name, age, roll_id, marks)
        self.students.append(student)
        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No Students Found!")
        else:
            for student in self.students:
                student.display()
                print("-" * 20)

    def search_student(self):
        roll_id = int(input("Enter Roll ID to Search: "))

        for student in self.students:
            if student.roll_id == roll_id:
                print("Student Found!")
                student.display()
                return

        print("Student Not Found!")

    def delete_student(self):
        roll_id = int(input("Enter Roll ID to Delete: "))

        for student in self.students:
            if student.roll_id == roll_id:
                self.students.remove(student)
                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")

    def update_marks(self):
        roll_id = int(input("Enter Roll ID: "))

        for student in self.students:
            if student.roll_id == roll_id:
                student.marks = float(input("Enter New Marks: "))
                print("Marks Updated Successfully!")
                return

        print("Student Not Found!")

    def display_topper(self):
        if not self.students:
            print("No Students Available!")
            return

        topper = self.students[0]

        for student in self.students:
            if student.marks > topper.marks:
                topper = student

        print("\nTopper Details")
        topper.display()


sms = StudentManagement()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Marks")
    print("6. Display Topper")
    print("7. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        sms.add_student()

    elif choice == 2:
        sms.view_students()

    elif choice == 3:
        sms.search_student()

    elif choice == 4:
        sms.delete_student()

    elif choice == 5:
        sms.update_marks()

    elif choice == 6:
        sms.display_topper()

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

    
