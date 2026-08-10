aboutToStock = ['java', 'go']
listOfBook = ["python", 'javascript', 'react', 'fastapi', 'node' ]
price2 = [40, 40]
priceOfBook = [100, 150, 120, 20, 10]

dict1 = dict(zip(listOfBook, priceOfBook))
dict2 = dict(zip(aboutToStock, price2))

print(dict2)
print(dict1.get('python'))

print(dict1.keys())
interest = input("What book are you looking for: ")
book = interest.lower()

if book in listOfBook:
    if book in dict1.keys():
        y = int(input("How much do you have?  "))
        if y >= dict1[book]:
            print("Book is available, go on with payment")
        else:
            print("Your money is not enough")
elif book in aboutToStock:
    print("Book is on the way, about to be stocked")
else:
    print("Book is not available")