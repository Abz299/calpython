# Our Inputs
Number_one = float(input("Enter your first number: "))
Number_two = float(input("Enter your second number: "))
operation = input("Select + - * /: ")

# Logic

if operation == '+':
    result1 = Number_one + Number_two
    print (result1)

elif operation == '-':
    result2 = Number_one - Number_two
    print (result2)

elif operation == '*':
    result3 = Number_one * Number_two
    print (result3)

elif operation == '/':
    result4 = Number_one / Number_two
    print (result4)

else:
    print("Invalid")