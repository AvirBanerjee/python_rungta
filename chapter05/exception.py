# n=10

# try:
#     result=5/n
#     print(result)
# except ZeroDivisionError:
#     print("CAnt divide zero with 5")

# print("program continues")
# print(n+5)
# print(n*5)

try:
    age = int(input("Enter your age: "))
    print("Next year you will be", age + 1)
except ValueError:
    print("Please enter a valid number")