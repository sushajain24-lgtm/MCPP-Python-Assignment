#program to perform simple calculator
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b


while True:
    print("\n--- Simple Calculator ---")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("5 - Exit")
    choice = input("Enter your choice (1-5)")
    if  choice in["1","2","3","4"]:
         
        a=int(input("enter a first number"))
        b=int(input("entera second number"))
        if choice == "1":
            print("Result:", add(a,b))
        elif choice == "2":
            print("Result:", subtract(a,b))
        elif choice == "3":
            print("Result:", multiply(a,b))
        elif choice == "4":
            print("Result:", divide(a,b))
    elif choice == "5":
       print("Exiting calculator. Goodbye!")
       break
        
    else:
      print("Invalid choice. Please enter a number from 1 to 5.")
        
