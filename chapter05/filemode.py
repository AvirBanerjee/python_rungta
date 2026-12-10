# with open("chapter05/sample.txt","w") as f:
#     f.write("Hello I am from First call")
#     f.write("\nHello I am from Second call call")
# with open("chapter05/sample.txt","a") as f:
#     f.write("\nHello I am from third call")
#     f.write("\nHello I am from fourth call call")    

with open("chapter05/download.jpeg","rb") as f:
    data=f.read()

with open("chapter05/cpy.jpeg","wb") as src:
    src.write(data)