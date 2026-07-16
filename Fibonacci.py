#fibonacci.py
def fibonacci(n):
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
             f = (n - 1) + (n - 2)
        return f
main = int(input("Enter the number of terms: "))
if main < 0:
    print("Please enter a positive integer.")
else:
      print("Fibonacci sequence:")
      for i in range(main):
          print(fibonacci(i))       