# #Calculator

print("Welecome to calculator!")

Operator_list = ["+","-","*","/"]
Operator = str(input(f"Please select an operator: {Operator_list} :"))

while Operator != Operator_list :
    print("You made a mistake please select again")
    Operator = str(input(f"Please select an operator: {Operator_list}"))

Number1 = input("Please enter number 1: ")

while type(Number1) != int :
    print("You made a mistake please enter again")
    Number1 = input("Please enter number 1: ")

if type(Number1) == int :
    iNumber1 = int(Number1)

Number2 = input("Please enter number 2: ")

while type(Number2) != int :
    print("You made a mistake please enter again")
    Number1 = input("Please enter number 2: ")

if type(Number2) == int :
    iNumber2 = int(Number2)

if Operator == "+":
    result = {iNumber1} + {iNumber2}
    print(f" {iNumber1} + {iNumber2} = {result}")
elif Operator == "-":
    result = {iNumber1} - {iNumber2}
    print(f" {iNumber1} - {iNumber2} = {result}")
elif Operator == "*":
    result = {iNumber1} * {iNumber2}
    print(f" {iNumber1} * {iNumber2} = {result}")
elif Operator == "/":
    result = {iNumber1} / {iNumber2}
    print(f" {iNumber1} / {iNumber2} = {result}")