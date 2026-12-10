# Program to print a star pyramid pattern using nested loops
rows = 5

for i in range(1, rows + 1):
    # Inner loop 1: print spaces
    for space in range(rows - i):
        print(" ", end="")
    # Inner loop 2: print stars
    for star in range(2 * i - 1):
        print("*", end="")
    print()


  


        
  
# Program to print multiplication tables from 1 to 10 as a neat grid
for i in range(1, 11):          
    for j in range(1, 11):       
        print(f"{i * j:4}", end="")
    print()


    
#Program to list all prime numbers between 1 and 100 using nested loops
print("Prime numbers between 1 and 100:")

for num in range(2, 101):           
    is_prime = True
    for divisor in range(2, num):
        if num % divisor == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
