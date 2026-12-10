# main.py 

import mymath

while True:
    print("\n--- Math Module Menu ---")
    print("1 - Factorial")
    print("2 - Check Prime")
    print("3 - Reverse Number") 
    print("4 - Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        n = int(input("Enter an integer: "))
        print(f"Factorial of {n}:", mymath.factorial(n))
    elif choice == "2":
        n = int(input("Enter an integer: "))
        if mymath.is_prime(n):
            print(f"{n} is a prime number.")
        else:
            print(f"{n} is not a prime number.")
    elif choice == "3":
        n = int(input("Enter an integer: "))
        print(f"Reversed number of {n}:", mymath.reverse_number(n))
    elif choice == "4":
            print("Exiting program. Goodbye!")
            break
    
    else:
            print("Invalid choice. Please select an option from 1 to 4.")
