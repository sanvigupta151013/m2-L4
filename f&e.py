try:
    num1, num2 = eval(input("enter two numbers here, seperated by comma : "))
    result = num1 / num2
    print("the result is", result)

except ZeroDivisionError as e:
    print("division by zero is an error!!", e)

except SyntaxError as ex:
    print("the correct input format is: 1,2", ex)

except :
    print("wrong input")

else:
    print("no exception occurred")

finally:
    print("this will execute no matter what")