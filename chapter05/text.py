sentences=["I am a developer\n","I am a researcher\n","I am a Trainer"]
# with open("chapter05/sample.txt","w") as f:
#     f.writelines(sentences)
#     print("\nI am shinchan",file=f)
#     f.write(str(12))#"12"
with open("chapter05/sample.txt","r") as f:
    # content=f.read(7)
    # print(type (content))
    # content=f.readline()
    # content=f.readlines()
    # print(content)
    # for line in f:
    #     print(line.strip())
    # print(f.tell())
    f.readline()
    # print(f.tell())
    print(f.seek(6))
    f.readline()


    