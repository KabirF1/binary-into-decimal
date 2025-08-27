binary = input("Enter binary number: ")  

decimal = 0
n = len(binary)

for i in range(n):
    for j in range(1): 
        if binary[i] == '1':
            decimal = decimal + (2 ** (n - 1 - i))

print("Decimal number is:", decimal)
