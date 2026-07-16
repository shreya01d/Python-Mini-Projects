#calculator
a =  int(input("enter first number:"))
b =  int(input("enter second number:"))

ley = int(input('''What do you want to do?
1.Sum
2.Subtract
3.Multiply
4.Division
choose(1/2/3/4)
  '''))
if ley == 1:
    sum = a + b
    print("sum =" , sum)
if ley == 2:
    if a>b:
        sub = a - b
        print("Difference = ", sub)
    if b>a:
        sub = b - a
        print("Difference = ", sub)
if ley  == 3:
    m = a*b
    print("Product  = ", m)
if ley  == 4:
    if a>b:
        d = a/b
        print("quotient = " , d)
    if b>a:
        d = b/a
        print("quotient = " , d)
   
 
print("bye! ( -\_/-)")
