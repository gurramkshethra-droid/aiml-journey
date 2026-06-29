import math
def dots(a,b):
    result=0
    for i in range(len(a)):
        result+=a[i]*b[i]
    return result
def sim(michael,students,names):
    bestname=""
    bestscore=-1
    score=0
    for i in range(len(students)):
        score=dots(michael,students[i])
        print(f"The score of {students[i]} is {score}")
        if score>bestscore:
            bestscore=score
            bestname=names[i]
    return bestname
names=["priya","sudha","krish","nandu"]
michael=[89,95,98]
students=[
    [86,83,97],
    [99,94,68],
    [78,83,97],
    [77,82,68]
]
print(f"The similar student is {sim(michael,students,names)}")