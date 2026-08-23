#rows=5
#for i in range(0,rows):
  #  for j in range (0,i+1):
  #      print("*",end=' ')
 #       print("\r")

#for i in range (rows,0,-1):
  #  for j in range (0, i -1):
#         print("*",end=' ')
 #        print("\r")

#num_rows = int(input("Enter the number of rows"));
#for i in range(0, num_rows):
  #  for j in range(0, num_rows - i - 1):
  #   print(end=" ")
  #  for j in range(0, i + 1):
   #  print("*", end=" ")
  #   print()

num_rows = int(input("Enter the number of rows"));
k = 1
for i in range(0, num_rows):
    for j in range(0, k):
        print("* ", end="")
    k = k + 1
    print()
    for j in range(0, k):
        print("* ", end="")
    k = k - 1