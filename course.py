courses = ["Python", "Java", "SQL", "Machine Learning"]

def display_courses():
    print("\n--- Available Courses ---")
    for course in courses:
        print("-", course)

def add_course():
    name = input("Enter course name: ")
    if name and name not in courses:
        courses.append(name)
        print("Course added successfully!")
    else:
        print("Invalid or duplicate course.")

def search_course():
    name = input("Enter course name to search: ")
    if name.lower() in [course.lower() for course in courses]:
        print(f"{name} course is available.")
    else:
        print(f"{name} course is not available.")
