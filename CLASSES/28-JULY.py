#LIST COMPREHENSION

listProject = [40, 20, 30, 10, 50, 30]
print(listProject)

listProject = [x**2 for x in listProject]
print(listProject)


fruits = [
    "Apples", 
    "Banana", 
    "Orange",
    "Mango",
    "Pineapple",
    "Grape",
    "Watermelon",
    "Strawberry"
    "Cherry",
    "Peach"
]

capFruits = [f + "fr" for f in fruits]
print(capFruits)


#TUPLE
#immutability and doesn't allow changing or modifying

tpl = (1)
print(type(tpl))