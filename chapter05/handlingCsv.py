import csv
# # data=[
# #     ["ravi","6379","23"],
# #     ["Priya","3794","24"],
# #     ["Amam","9736","25"],
# #     ["jhon","8578","26"]
# # ]
# students = [
#     {"name": "Ravi", "age": 20, "marks": 85},
#     {"name": "Priya", "age": 22, "marks": 92},
#     {"name": "Aman", "age": 21, "marks": 78}
# ]
# with open("chapter05/students.csv","w",newline="") as f:
#     fields=["name","age","marks"]
#     writer = csv.DictWriter(f,fieldnames=fields)
#     writer.writeheader()
#     writer.writerows(students)
# with open("chapter05/students.csv","r") as f:
#     reader=csv.DictReader(f)
#     for row in reader:
#         print(row["name"])
# with open("chapter05/students.csv","w",newline="") as f:
#     writer=csv.writer(f)
#     writer.writerow(["name","rollno","marks"])
#     writer.writerows(data)
# with open("chapter05/students.csv","r") as f:
#     reader=csv.reader(f)
#     for row in reader:
#         print(row)

# with open("chapter05/students.csv","a",newline="") as f:
#     writer=csv.writer(f)
#     writer.writerow(["avir","27","78"])
    
with open("chapter05/students.csv","r",newline="") as f:
    reader=csv.reader(f,delimiter="\t")
    for row in reader:
        print(row)  