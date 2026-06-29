import math
def dots(a,b):
    result=0
    for i in range(len(a)):
        result+=a[i]*b[i]
    return result
def rec(order,restaurants,names):
    scores=[]
    score=0
    for i in range(len(restaurants)):
        score=cosinesimm(order,restaurants[i])
        print(f"{names[i]} is {score:.2f}")
        scores.append(score)
    bestscore=max(scores)
    bestindex=scores.index(bestscore)
    print(f"The top recommended is {names[bestindex]}")
    worstscore=min(scores)
    worstindex=scores.index(worstscore)
    print(f"The least recommended is {names[worstindex]}")
def mag(a):
    target=0
    for i in range(len(a)):
        target+=a[i]*a[i]
    return math.sqrt(target)
def cosinesimm(a,b):
    dot=dots(a,b)
    na=mag(a)
    nb=mag(b)
    if na==0 or nb==0:
        return 0
    else:
        return dot/(na*nb)
names=["chitti babu","pista house","kritunga","mc donalds"]
order=[8,5,6,2]
restaurants=[
    [6,3,7,2],
    [9,4,8,4],
    [8,3,7,1],
    [7,2,8,5]
]
rec(order,restaurants,names)