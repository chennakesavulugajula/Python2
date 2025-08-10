'''f=open("newfile.txt",'x')
f=open("newfile.txt",'w')
f.write("this is the first line of sentence in the newfile.txt")
f=open("newfilt.txt",'r')
print(f.read())
f.close()'''
import os
if os.path.exists("demofile.txt"):
    f=open("demofile.txt",'r')
    print(f.read())
    f.close()
else:
    print("file not found")
