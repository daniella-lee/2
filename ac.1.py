def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

try:
    a=float(input("first number: "))
    op=input("choose +,-,*,/: ")
    b=float(input("second number: "))

    if op=="+":
        result=add(a,b)
    elif op=="-":
            result=subtract(a,b)
    elif op=="*":
                result=multiply(a,b)
    elif op=="/":
                result=divide(a,b)

    print("result is: ", result)

except ValueError:
    print("that is notttt a number;;;")

except ZeroDivisionError:
      print("error!!!!! cant divide by 0")