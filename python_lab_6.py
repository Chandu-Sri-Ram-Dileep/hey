n=int(input("enter a number"))
a=0
while(n>0):
    a=n%10+10*a
    n=n//10
print(a)