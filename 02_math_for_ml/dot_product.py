import math
def dots(a,b):
    result=0
    for i in range(len(a)):
        result+=a[i]*b[i]
    return result
a=[]
b=[]
n=int(input("Enter dimensions:"))
for i in range(n):
    a.append(int(input(f"Enter a{i}  ")))
    b.append(int(input(f"Enter b{i}  ")))
print(f"The dot product is {dots(a,b)}")