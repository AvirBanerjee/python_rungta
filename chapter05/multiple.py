# try:
#     a=int(input("enter the first number :"))
#     b=int(input("enter the second number :"))
#     print("Result:",a/b)
# except (ZeroDivisionError,ValueError) as e:
#     print("Invalid value",e) 
# print("completed!!")

try:
    a=int(input("enter the first number :"))
    b=int(input("enter the second number :"))
    print("Result:",a/b) 
except ZeroDivisionError:
    print("value should not be zero",)
except Exception:
    print("genral error") 