import math
def mag(a):
    target=0
    for i in range(len(a)):
        target+=a[i]*a[i]
    return math.sqrt(target)
a=[]
unit=[]
n=int(input("Enter dimensions:"))
for i in range(n):
    a.append(int(input(f"Enter a{i}  ")))
for i in a:
    unit.append(i/mag(a))
print(f"The unit is {unit}")