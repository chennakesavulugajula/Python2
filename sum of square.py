n=int(input("enter the value for n:"))
s=0
c=0
for i in range(1,n+1):
    s+=i**2
    c+=i**3
print("sum of squares of given numbers is:",s)
print("sum of cubes of given numbers is:",c)
