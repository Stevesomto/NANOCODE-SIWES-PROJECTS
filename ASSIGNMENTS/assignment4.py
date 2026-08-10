# Develop a menu-driven application that manages students' academic records. 

# Initial Data: 

students = { 
    "STD001": {"name":"Emma","score":85}, 
    "STD002": {"name":"Ada","score":72}, 
    "STD003": {"name":"John","score":60} 
    }

print("Welcome to the Student Academic Records Management System")
print("Please select an option from the menu below:")
print("1. View all students")
print("2. Add a new student")
print("3. Update a student's score")
print("4. Delete a student")
print("5. Search for a student")
print("6. Display students who passed")
print("7. Display students' grades")
print("q. Quit")
print("m. Display menu options")


while True:
    choice = input("Enter your choice (1-7) or 'q' to quit or 'm' to display menu: ")
    if choice == '1':
        print("List of all students:")
        for student_id, student_info in students.items():
            print(f"ID: {student_id}, Name: {student_info['name']}, Score: {student_info['score']}")
    
    elif choice == '2':
        student_id = input("Enter new student ID: ").lower()
        name = input("Enter student name: ")
        score = int(input("Enter student score: "))
        students[student_id] = {"name": name, "score": score}
        print(f"Student {name} added successfully.")
    
    elif choice == '3':
        student_id = input("Enter student ID to update score: ").lower()
        if student_id in students:
            new_score = int(input("Enter new score: "))
            students[student_id]['score'] = new_score
            print(f"Score for {students[student_id]['name']} updated to {new_score}.")
        else:
            print("Student ID not found.")
            
    elif choice == '4':
        student_id = input("Enter student ID to delete: ").lower()
        if student_id in students:
            del students[student_id]
            print(f"Student with ID {student_id} deleted successfully.")
        else:
            print("Student ID not found.")
    
    elif choice == '5':
        students_id = input("Enter student ID to search:  ").lower()
        if students_id in students:
            print(f"ID: {students_id}, Name: {students[students_id]['name']}, Score: {students[students_id]['score']}")
        else:
            print("Student ID not found.")
    
    elif choice == '6': 
        print("Students who passed (score >= 50):")
        for student_id, student_info in students.items():
            if student_info['score'] >= 50:
                print(f"ID: {student_id}, Name: {student_info['name']}, Score: {student_info['score']}")
    
    elif choice == '7':
        print("Students' grades:")
        for student_id, student_info in students.items():
            score = student_info['score']
            if score >= 90:
                grade = 'A'
            elif score >= 80:
                grade = 'B'
            elif score >= 70:
                grade = 'C'
            elif score >= 60:
                grade = 'D'
            else:
                grade = 'F'
            print(f"ID: {student_id}, Name: {student_info['name']}, Score: {score}, Grade: {grade}")
    
    elif choice.lower() == 'm':
        print("Menu Options:")
        print("1. View all students")
        print("2. Add a new student")
        print("3. Update a student's score")
        print("4. Delete a student")
        print("5. Search for a student")
        print("6. Display students who passed")
        print("7. Display students' grades")
        print("'q' to quit the application.")
    
    else: 
        if choice.lower() == 'q':
            print("Exiting the Student Academic Records Management System. Goodbye!")
            break  

