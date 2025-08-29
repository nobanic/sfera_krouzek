print("Hello world\nHello\nHello ")
#\n = new line

#input("What is your name ")
#print ("Hello " + input("What is your name "))

#name = input("What is your name ")
#print(name)

#user = input("What is your name ")
#length = len(user)
#print (length)

#print("Band generator name")
#city = input("V jakém městě jsi se narodil ")
#pet = input("Jak se jmenuej tvůj mazlíček ")
#print ("Your band name can be" + city," ",pet)
#print("Hello"[0]) Subscripting
#name = input("What is your name")
#lenght = len(name)
#print (lenght)
#height = 1.65 
#weight = 84
#bmi = (weight / height)
#print (round(bmi, 2))
#int = floor round= nad 0.5? 
#total_bill = int (input ("your total bill: "))
#tip = int (input ("How big tip? in % "))
#People = int (input ("How many people? "))
#end = ((total_bill * (1+tip /100)) / People)
#print (round(end, 2))

#print ("Welcome to rollercoaster")
#height = int(input("What is your height in cm?"))

#if height >= 120:
#    print ("You can ride rollercoaster")
#    age = int(input("How old are you? "))
#
#    if age >= 18:
#        print (" pay 100CZk")
#    elif age <= 12:
#        print ("Pay 25czk")
#    else:
#        print ("pay 50CZk")
#else:
#    print ("you too small")

#number= int(input("Your number: "))
#if number % 2:
#    print("Its odd number")
#else:
#   print ("Its even number")

#weight = 70
#height = 1.85
#
#bmi = weight / (height ** 2)
#print (bmi)

#if bmi <18.5:
#    print("Underweight")
#elif bmi > 25:
#    print("Overweight")
#else:
#    print("normal")
bill = 0
print("Welcome to Python pizza")
size = input("What size do you want? S, M or L: ")
if size == "S":
    bill = (bill + 15)
elif size == "M":
        bill = (bill + 20)
elif size == "L":
     bill = (bill + 25)
else:
    print("Typed wrong input")

pepperoni = input("Do you want pepperoni? Y or N: ")
if size == "S" and pepperoni == "Y":
    bill = (bill + 2)
elif pepperoni == "Y":
    bill = (bill + 3)
else:
    print("Typed wrong input")

extra_cheese = input("Do you want extra cheese? Y or N: ")
if extra_cheese == "Y":
    bill = (bill + 1)

if not bill >= 29:
    print ("More money plz")

print (f"Final bill: {bill}$")

