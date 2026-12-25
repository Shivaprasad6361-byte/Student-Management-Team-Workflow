from student import add_student, display_students
from course import display_courses, add_course, search_course
from welcome import welcome_message

def main():
    welcome_message()

    while True:
        print("\n1. Register Student")
        print("2. Display Students")
        print("3. Display Courses")
        print("4. Add Course")
        print("5. Search Course")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            display_courses()
        elif choice == "4":
            add_course()
        elif choice == "5":
            search_course()
        elif choice == "6":
            print("Thank you for using the application!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
