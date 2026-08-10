#CONTROL STRUCTURE

listOfBooks = ["Python", "Django", "FastAPI", "react", "nodes.js","next.js"]
aboutToStuck = ["java", "GO"]
booksPrice = [200, 100, 10, 340, 220, 102]
booksPrice2 = [430, 550]

dict1 = dict(zip(listOfBooks, booksPrice))
dict2 = dict(zip(aboutToStuck, booksPrice2))

interest = input("Enter the book you are looking for: ").capitalize()
if interest in listOfBooks:
    if interest in dict1.key():
        book = int(input("How much do you have: "))
        if book == dict1.get(interest):
            print("Book is available, go on with payment")
elif interest in aboutToStuck:
    print("The book you want", interest, "is on the way")
else: 
    print("The book you want", interest, "is not available ")





# if interest in listOfBooks:
#     print("The book you want", interest, "is available ")
# elif interest in aboutToStuck:
#     print("The book you want", interest, "is on the way")
# else: 
#     print("The book you want", interest, "is not available ")
    

#THIS PRINT ALL THE LIST OF BOOKS IN THE LIST
for i in listOfBooks:
    print(i)


# STUDENT RESULT 
LabWorkCa = int(input("Enter the student CA score: "))
ExamScore = int(input("Enter the student Exam score: "))
score = LabWorkCa + ExamScore
name = input("Enter your name: ").capitalize()

if score >= 70: 
    grade = 'A'
    print(f'{name} your score is {score} and your grade is {grade} therefore, you passed the exam')
elif score >= 60:
    grade = 'B'
    print(f'{name} your score is {score} and your grade is {grade} therefore, you passed the exam')
elif score >= 50:
    grade = 'C'
    print(f'{name} your score is {score} and your grade is {grade} therefore, you passed the exam')
elif score  >= 40:
    grade = 'D'
    print(f'{name} your score is {score} and your grade is {grade} therefore, you passed the exam')
elif score  >= 31:
    grade = 'E'
    print(f'{name} your score is {score} and your grade is {grade} therefore, you passed the exam')

else: 
    grade = 'F'
    print(f"{name} your score is {score} and your grade is {grade}, therefore, you failed the course")
