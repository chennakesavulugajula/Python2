#linear search
l=list(map(int,input().split()))
a=int(input("enter the value for a:"))
count=0
for i in range(len(l)):
    if l[i]==a:
        count+=1
        index=i
if count==1:
    print("match found at index",index)
else:
    print("match not found")
