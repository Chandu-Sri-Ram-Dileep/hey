number_1=int(input("enter a number"))
number_2=int(input("enter another number"))
list_for_fabbo_sequence=[number_1,number_2]
while(len(list_for_fabbo_sequence)<10):
   number_3=number_1+number_2
   list_for_fabbo_sequence.append(number_3,)
   number_1=number_2
   number_2=number_3
print(list_for_fabbo_sequence)  