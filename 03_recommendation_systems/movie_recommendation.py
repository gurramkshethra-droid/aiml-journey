import math
def dots(a,b):
    result=0
    for i in range(len(a)):
        result+=a[i]*b[i]
    return result
def rec(user,movies,names):
    bestmoovie=""
    bestscore=-1
    score=0
    for i in range(len(movies)):
        score=dots(user,movies[i])
        print(f"The score of {movies[i]} is {score}")
        if score>bestscore:
            bestscore=score
            bestmoovie=names[i]
    return bestmoovie 
names=["RRR","Bahubali","Saaho","Kalki"]
user=[9,5,8]
movies=[
    [6,3,7],
    [9,4,8],
    [8,3,7],
    [7,2,8]
]
print(f"The recommended movie is {rec(user,movies,names)}")