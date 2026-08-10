#LETS FIND THE ARITHMETIC OPERATORS IN PYTHON

num1 = 10
num2 = 5

#addition
print(f" The addition of { num1} and {num2} is: ",  num1 + num2)

#subtraction
print(f" The subtraction of { num1} and {num2} is: ",  num1 - num2)

#multiplication
print(f"The multiplication of {num1} and {num2} is: ", num1 * num2)

#division
print(f"The division of {num1} and {num2} is: ", num1 / num2)


y = 15
x = 10

print(y>=x)

# double equal to == means comparison or to check if two conditions are the same 
w = "stephen"
x = "stephen"

if w == x:
    print("They are equal")
else:
    print("They are not equal")

#LOGICAL OPERATORS = AND/OR/NOT - USED TO COMPARE MORE THAN ONE ARTICLE OR CONDITION
o = 20
m = 10

if m and o == True:
    print("Both are true")
else: 
    print("Both are not true")

if m or o == True:
    print("One of them is true")
    
    
#create a little e-commerce program that will check if a user is eligible to buy a product or not.
price_of_goods = 200000

age = int(input("Enter your age: "))
payment = float(input("Enter your payment amount: "))

if not (age >= 18) and payment >= price_of_goods:
    print("Congratulations.. you can buy the goods")
else:
    print("Sorry you cannot buy the goods")