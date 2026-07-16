#number guessing game -the program p12icks a number and the user have to guess it
import random
a = random.randint(1,170)
print("I have picked a number between 1 and 170." \
" Try to guess in less than 7 attempts ")
counter: int = 0
while True:

    g = int(input("Enter your guess:"))
    if g > a:
        print("Try Again! Go lower")
        counter += 1
    if g < a:
        print("Try Again! Go Higher")
        counter +=1
    if counter >= 7:
        print("yeet!!!!!!") 
        print("The Number was" ,a,  " Better Luck Next Time !")     
        break  
    if g == a:
        counter += 1
        print('Congratulations! You Got It.')
        print("You took",counter ,"attempts")
        if counter <= 7:
            print("Whoa! You're a Genius.")
        break
    

