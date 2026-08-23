def decimal_into_binary(decimal_1):
    decimal=int(decimal_1)
    print("the given decimal number",decimal,"in binary is :",bin(decimal ))
def decimal_into_octal(decimal_1):
    decimal=int (decimal_1)
    print("the given decimal number", decimal, "in octal is :", oct(decimal))
def decimal_into_hexadecimal(decimal_1):
    decimal = int(decimal_1)
    print("the given decimal number", decimal, "in hexadecimal is :", hex(decimal))
decimal_1=int(input("enter the decimal number :"))
decimal_into_binary(decimal_1)
decimal_into_octal(decimal_1)
decimal_into_hexadecimal(decimal_1)
'''
decimal_1=int(input("enter the decimal number :"))
print("in binary is :",bin(decimal ))
print("in octal is :", oct(decimal))
print("in hexadecimal is :", hex(decimal))
'''