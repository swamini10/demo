num=int(input("enter num:"))
if num%2==0:
	if num%3==0:
		print("divisible by 2 and 3")
	else:
		print("divisible by 2 not divisible 3") 
else :
	if num%3==0:
		print("divisible by 3 not divisible 2")
	else:	
		print("not divisible by 2 not divisible 3") 