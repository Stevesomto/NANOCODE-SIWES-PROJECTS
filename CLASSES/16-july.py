#STRING FORMATTING

#Different ways to format strings in Python

# age = input("Enter your age: ")

#NUMBER 1
# # text = "My age is {} years old  ".format(age)

# #NUMBER 2
# # text = f"My age is {age} years old"


# #STRING ESCAPE METHODS

# #NEW LINE STRING METHOD
# # print("The names are \nStephen \nJohn")

# # #TAB STRING METHOD
# # print("Hello, \tMy name is John")

# # #OWNERSHIP OF STRINGS
# # print("My mother\'s name is Mary")


# # #INDEXING IN STRING
# # text = "Stephen"
# # list = ["COme", "Go"]


# # print(text[0])
# # print(text[1])
# # print(text[2])
# # print(text[3])
# # print(text[4])
# # print(text[5])
# # print(text[6])


# text = "Programming"
# print(text[2:15]) 
# #i want to print the first and third characters
# print(text[0])  # First character
# print(text[2])  # Third character
# print(text[0:9])  # First nine characters
# print(text.find("m"))  # Find the index of the substring "m"

# #SLICING
# print(text[0:9:2])  

# print(text.find("g"))  


# #TO FIND THE LENGHT OF A STRING

# print(len(text)) 

# #TO PRINT THE INDEX OF EACH LETTER
# for x in range(len(text)):
#     print(x,text[x])


# name = "Dominion"
# state = "ENugu STate"    
# age = "20"
# print(f"My name is {name}, i am from {state} and i am {age} year old")

num1 = "2"
num2 = "4"

total = num1 + num2 
print(total)

