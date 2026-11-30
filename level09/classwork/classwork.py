number = -7
if number > 0:
    print("positive")
if number < 0:
    print("negative")
if number == 0:
    print("zero")

age = 20
if age >= 18:
    print("adult")
else: print("minor")


grade = 45
if grade < 0 or grade > 100:
    print("invalid grade")
elif grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
else: print("F")

day = int(input("enter any number 1-7: "))
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("invalid day")

price = int(input("enter initial price of product: "))
if price > 500:
    print("discount = 20% ")
elif price >= 200:
    print("discount = 10% ")
else:
    print("no discount")


number = int(input("enter an integer: "))
if number % 2 == 0:
    print("even")
else:
    print("odd")