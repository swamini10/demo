n1=10
n2=20
n3=44
n4=67
if(n1>n2)and (n1>n3)and (n1>n4):
    largest =n1
elif(n2>n1)and (n2>n3)and (n1>n4):
   largest =n2
elif(n3>n1)and (n3>n2)and (n3>n4):
   largest =n3
else:
  largest =n4
print("largest number =",largest)