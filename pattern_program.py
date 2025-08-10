'''n=int(input("enter the value for n:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n or j==1 or j==n:
            print("*",end=" ")
        else:
            print("  ",end=" ")
    print()
* * * * * 
*       * 
*       * 
*       * 
* * * * * 
n=int(input("enter the value for n:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==n or i==j or j==1:
            print("* ",end="")
        else:
            print("  ",end=" ")
    print()
    enter the value for n:5
*             
* *          
*    *       
*       *    
* * * * *'''
n=int(input("enter the value for n:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or i==n or i==j:
            print("* ",end="")
        else:
            print("  ",end=" ")
    print()


  
