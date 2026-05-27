#Calculator
#This program prompts user for two numbers, an opperator, and prints the result of the opperation
#init
#Functions
def main():
    num1 = int(input("Please enter number 1: "))
    num2 = int(input("Please enter number 2: "))
    op = input("Please enter the opperator(+,-,*,/): ")

    if op == "+":
        print( calc_sum(num1,num2))
    if op == "-":
        print( calc_sub(num1,num2))
    if op == "*":
        print( calc_mult(num1,num2))
    if op == "/":
        print( calc_div(num1,num2))
def calc_sum(x,y):
    total = x + y
    return(total)

def calc_sub(x,y):
    total = x - y
    return(total)
def calc_mult(x,y):
    total = x * y
    return(total)
def calc_div(x,y):
    total = x / y
    return(total)
#main
main()
