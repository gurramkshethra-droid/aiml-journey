import math
def mag(a):
    target=0
    for i in range(len(a)):
        target+=a[i]*a[i]
    return math.sqrt(target)
def cost(a,b):
    result=0
    for i in range(len(a)):
        result+=a[i]*b[i]
    return result
def cosinesimm(a,b):
    dot=cost(a,b)
    na=mag(a)
    nb=mag(b)
    return dot/(na*nb)
a=[]
b=[]
n=int(input("Enter dimensions:"))
for i in range(n):
    a.append(int(input(f"Enter a{i}  ")))
    b.append(int(input(f"Enter b{i}  ")))
print(f"The dot product is {cost(a,b)}")
print(f"The cosine similarrity is {cosinesimm(a,b)}")