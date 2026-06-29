import math
def mag(a):
    target=0
    for i in range(len(a)):
        target+=a[i]*a[i]
    return math.sqrt(target)
a=[]
b=[]
n=int(input("Enter dimensions:"))
for i in range(n):
    a.append(int(input(f"Enter a{i}  ")))
    b.append(int(input(f"Enter b{i}  ")))
print(f"The magnitude is {mag(a)}")
print(f"The magnitude is {mag(b)}")