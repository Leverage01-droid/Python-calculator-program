# allow user to input the numbers and operators
num1 = input("First number: ")
operation = input("Operator (+, -, *, /): ")
num2 = input("Second number: ")

# build the combination
combination = num1 + operation + num2

# evaluate the combination as math
answer = eval(combination)

print("The answer is:", answer)


