'''arm strong number 0 1 153 370 371 and 407
num=int(input("enter the value for n:"))
s=0
a=str(num)
for i in a:
    s=s+int(i)**len(a)
if num==s:
    print(num,"is armstrong number")
else:
    print("not a armstrong number")'''
print("we have to print the armstrong numbers present in between 1 to 1000")
a=[]
for i in range(1,1000):
    num=str(i)
    s=0
    for i in num:
        s+=int(i)**len(num)
    if s==int(num):
        a.append(int(num))
print(a)
print(len(a))
    
