def fact(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return n*fact(n-1)
n=int(input("enter the value for n:"))
a=fact(n)
s=str(a)
print(s)
'''3628800'''
l=[]
for i in s:
    l.append(int(i))
print(l)
print("length of l is:",len(l))
co=l.count(0)
print(co)

    

