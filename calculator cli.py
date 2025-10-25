
print("Welcome to CLI Calculator. Type 'exit' to quit.")

history = []
last_result = None

while True:
    
    input1 = input("Enter first number (or 'exit' to quit): ").strip()
    if input1.lower() in ('exit', 'quit'):
        break
    if input1 == 'ans' and last_result is not None:
        num1 = last_result
    else:
        try:
            num1 = float(input1)
        except:
            print("Invalid number. Try again.")
            continue

    
    op = input("Enter operator (+, -, *, /): ").strip()
    if op not in ('+', '-', '*', '/'):
        print("Invalid operator. Try again.")
        continue

    
    input2 = input("Enter second number (or 'ans'): ").strip()
    if input2 == 'ans' and last_result is not None:
        num2 = last_result
    else:
        try:
            num2 = float(input2)
        except:
            print("Invalid number. Try again.")
            continue

    
    if op == '/' and num2 == 0:
        print("Cannot divide by zero.")
        continue

    
    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        result = num1 / num2

    
    print(f"{num1} {op} {num2} = {result}")
    history.append(f"{num1} {op} {num2} = {result}")
    last_result = result
print("\nThanks for using CLI calculator!")





