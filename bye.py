valid = False

while not valid:
    try:
        n = int(input("enter a number here: "))
        print("the number is", n)

        if n%2 == 0:
         print("bye bye")
         valid = True

    except ValueError as ex:
        print("invalid", ex)