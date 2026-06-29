import math
def sigmoid(a):
    return 1/(1+math.exp(-a)) 
print(sigmoid(0))
print(sigmoid(2))