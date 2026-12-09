try: 
    number = int(input("enter a number here: "))
    print("the number is", number)

except ValueError as hi:
    print("exception occurred", hi)