#Calculator

print("Welecome to calculator!")

Operator_list = ["+","-","*","/"]
Operator = str(input(f"Please select an operator: {Operator_list} :"))

while Operator not in Operator_list :
    print("You made a mistake please select again")
    Operator = str(input(f"Please select an operator: {Operator_list} :"))

Number1 = input("Please enter number 1: ")

while Number1.isdigit() != True :
    print("You made a mistake please enter again")
    Number1 = input("Please enter number 1: ")

iNumber1 = int(Number1)

Number2 = input("Please enter number 2: ")

while Number1.isdigit() != True :
    print("You made a mistake please enter again")
    Number1 = input("Please enter number 2: ")


iNumber2 = int(Number2)

if Operator == "+":
    result = iNumber1 + iNumber2
    print(f" {iNumber1} {Operator} {iNumber2} = {result}")
elif Operator == "-":
    result = iNumber1 - iNumber2
    print(f" {iNumber1} {Operator} {iNumber2} = {result}")
elif Operator == "*":
    result = iNumber1 * iNumber2
    print(f" {iNumber1} {Operator} {iNumber2} = {result}")
elif Operator == "/":
    result = iNumber1 / iNumber2
    print(f" {iNumber1} {Operator} {iNumber2} = {result}")


