'''n=int(input("enter the value for n:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end=" ")
    n=n-1
    print()
rows=int(input("enter the value for rows:"))
num=1
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num+=1
    print()
n=int(input("enter the value for n:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end=" ")
    print()
rows = int(input("Enter the row size for the pattern: "))
for i in range(1, rows + 1):  # Outer loop for rows
    for j in range(1, rows + 1):  # Inner loop for columns
        if i == 1 or i == rows or j == 1 or j == rows:  # Print numbers only on borders
            print(j, end=" ")
        else:
            print(" ", end=" ")  # Print space inside
    print()  # Move to the next line'''
n=int(input("enter the value for n:"))
for i in range(1,n+1):
    for j  in range(1,n+1):
        if (i+j)%2==0:
            print("1",end=" ")
        else:
            print("0",end=" ")
    print()
