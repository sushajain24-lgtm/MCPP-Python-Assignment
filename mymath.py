# mymath.py 

def factorial(n):
    if n < 0:
        return 
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


 
def reverse_number(n):
    sign = -1 if n < 0 else 1
    reversed_digits = int(str(abs(n))[::-1])
    return sign * reversed_digits
