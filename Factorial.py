#Factorial
# This function calculates the factorial of a given number n.
def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
main = int(input("Enter a number to calculate its factorial: "))
if main < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"The factorial of {main} is {factorial(main)}")