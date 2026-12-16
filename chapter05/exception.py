
# try:
#     with open("chapter05/hello.txt","r") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("File not found")        

# print("author->Ashutosh")

# age=None
# try:
#     age=int(input("enter your age"))
#     if(age>18):
#         print("eligible to vote")
#     else:
#         print("Not eligible") 
# except ValueError as e:
#     print("please enter a valid value",e) 
# else:
#     print("Success",age) 
# finally:
#     print("Try-except exception worked")
# print("your input was",age)

# while True:
#     try:
#         n=int(input("enter new password"))
#         print("your password is",n)
#         exit()
#     except ValueError:
#         print("please enter valid integer value")
        

def set_age(age):
    if age <0:
        raise ValueError("age is in negative")
    else:
        return age         
try:
    n=int(input("enter your age"))
    result=set_age(n)
except ValueError as e:
    print(e)    
    raise