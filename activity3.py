def bitsnum(n):
    count = 0
    while n>0:
        n = n>>1
        count+=1
    return count

number = int(input("Enter your number:"))
print("Total bits : ",bitsnum(number))