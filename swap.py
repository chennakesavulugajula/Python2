#swap two variables without using of third variable
'''a=int(input("enter the value for a:"))
b=int(input("enter the value for b:"))
print("before swapping:",(a,b))
a=a+b
b=a-b
a=a-b
print("after swapping:",(a,b))'''
a=2
b=3
a,b=b,a
print(a,b)
temp=a
a=b
b=temp
