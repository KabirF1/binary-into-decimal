decimal = int(input("Enter a decimal number: "))
binary = ""

for i in range(decimal):
    for j in range(1):  
        if decimal == 0:
            break
        binary = str(decimal % 2) + binary
        decimal = decimal // 2
        break  

print("Binary number is:", binary)
