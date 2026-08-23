#num1=12
#num2=30
#num3=5
num1=int(input("enter a num1 :"))
num2=int(input("enter a num2 :"))
num3=int(input("enter a num3 :"))
if(num1>num2)and(num1>num3):
    largest=num1
elif(num2>num1)and(num2>num3):
    largest=num2
else:
    largest=num3
    print("largest number is ",largest)
