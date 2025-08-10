l=list(map(int,input("enter the list of eliments:").split()))
key=int(input("enter the value for key"))
l.sort()
low=0
high=len(l)-1
mid=(low+high)//2
if l[mid]==key:
    print("eliment is found at index",mid)
elif key>l[mid]:
    mid=mid+1
elif key<l[mid]:
    low=low+1
else:
    print("eliment is found")
