'''n=int(input("enter the value for n:"))
for i in range(1,n+1):
    print("squre of",i,"is",i**2)
a=list(map(int,input().split()))
print("array a is:",a)
for i in range(len(a)):
    print(a[i])'''
a=list(map(int,input().split()))
print(a)
print(sum(a))
s=0
for i in range(len(a)):
    s=s+a[i]
print(s)
