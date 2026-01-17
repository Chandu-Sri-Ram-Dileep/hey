n=int(input("enter the number"))
a=0
sum=0
for i in range(n+1):
    sum=sum+a
    a=2+a*10
print(sum)