a = int(input("A - Enter binary(1 or 0):"))
b = int(input("B - Enter binary(1 or 0):"))
c = int(input("C - Enter binary(1 or 0):"))
q = 0
def circuitprob(a,b,c):
    q =(a&b) | ((b|c) & (b&c))
    return q

print("q is",circuitprob(a,b,c))