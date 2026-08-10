import random, string

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(20):
    password += random.choice(characters)
    
print(password)

