import sys

Number_one = float(sys.argv[1])
Number_two = float(sys.argv[2])
Operation = sys.argv[3]

if Operation == "+": 
    result = Number_one + Number_two 
elif Operation == "-": 
    result = Number_one - Number_two 
elif Operation == "*": 
    result = Number_one * Number_two 
elif Operation == "/": 
    result = Number_one / Number_two 

else:
    print("Invalid argument passed")

print(result)