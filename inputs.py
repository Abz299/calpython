import sys

# Our Inputs
Number_one = float(sys.argv[1])
Number_two = float(sys.argv[2])
operation = input(sys.argv[3])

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