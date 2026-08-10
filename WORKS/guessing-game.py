import random 

fruits = ['Coconut', 'Paw-Paw', 'Grape', 'Cashew', 'Pineapple', 'Guava', 'kiwi']

fruit_check = random.choice(fruits).lower()

# print(fruit_check)
# print("Debug", fruit_check)
print("WELCOME TO FRUIT GUESSING GAME")

while True: 
    attempt = input("Guess the fruit: ").lower()
    if attempt == fruit_check:
        print("Awesome, this is great")
        break
    else:
        print("Wrong, but good attempt")