# file_obj=open("chapter05/notes.txt","w")

# file_obj.write("I am have been disapointed") 
# file_obj.write("\nI am have been more  disapointed")
# file_obj.close()

# file_obj=open("chapter05/notes.txt","r")
# print(file_obj.read())
# file_obj.close()


with open("chapter05/notes.txt","r") as file_obj:
    print(file_obj)