def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 == 0:
        return "Infinity" 
    else:
        return n1 / n2
    
operators = {
    "+": add,
    "-": sub,
    "*": multiply,
    "/": divide
}    

def calculator():
    
    num1 = float(input("Enter the first number: "))
    should_accumulate = True
    
    while should_accumulate:
        for symbols in operators:
            print(symbols)

        operator = input("Enter the operator: ")
        num2 = float(input("Enter the next number: "))

  
        calculation_function = operators[operator]
        answer = calculation_function(num1, num2)

        print(f"{num1} {operator} {num2} = {answer}")

        choice = input(f"Enter 'y' to continue with {answer}, or 'n' for new calculation: ").lower()

        if choice == "y":
            num1 = answer
        else: 
            should_accumulate = False
            calculator() # Start a fresh calculation

calculator()


     
