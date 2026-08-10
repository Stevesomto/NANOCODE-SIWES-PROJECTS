#CALCULATING A BMI 
""" THIS IS MY CODE ON HOW I CALCULATED THE BMI"""

#FIRST, I ASKED THE USER FOR SOME INPUTS

name =  input("What is your name: ")
weight = float(input("What is your weight in kg: "))
height = float(input("What is your height in meters: "))

#TO AVOID GETTING MULTIPLE DECIMAL PLACES, I ROUNDED THE BMI TO 3 DECIMAL PLACES
BMI = round(weight / (height ** 2), 3)

#SO I DID A COMPARISON CHECK 

standard_BMI = 20

if BMI == standard_BMI:
    print(f" Your BMI is {BMI}, therefore, you're healthy")
elif BMI < standard_BMI:
    print(f" Your BMI is {BMI}, therefore, it is low")
else: 
    print(f" Your BMI of {BMI}, is too high")
