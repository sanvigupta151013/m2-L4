try:
    age = int(input("Please enter your age: "))
    if age%2 == 0:
        print("Age is even.")
    else:
        print("the age is odd")
except ValueError:
    print("Please enter a valid integer for your age.")