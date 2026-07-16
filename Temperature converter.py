#Temperature converter
def celsius_to_fahrenheit(celsius):
    f = (celsius * 9/5) + 32
    return f
def fahrenheit_to_celsius(fahrenheit):
    c = (fahrenheit - 32) * 5/9
    return c
def kelvin_to_celsius(kelvin):
    c = kelvin - 273.15
    return c    
def kelvin_to_fahrenheit(kelvin):
    c = kelvin - 273.15
    f = (c * 9/5) + 32
    return f
def celsius_to_kelvin(celsius):
    k = celsius + 273.15
    return k            
def fahrenheit_to_kelvin(fahrenheit):
    c = (fahrenheit - 32) * 5/9
    k = c + 273.15
    return k
q = input("Enter the temperature value: ")
menu = input('''Enter the conversion type (Choose a number): 
             1. C to F, 
             2. F to C, 
             3. K to C, 
             4. K to F, 
             5. C to K, 
             6. F to K 
             or 'quit' to exit: ''')
if menu == "1":
    result = celsius_to_fahrenheit(float(q))
    print(f"{q} Celsius is equal to {result} Fahrenheit")
elif menu == "2":
    result = fahrenheit_to_celsius(float(q))
    print(f"{q} Fahrenheit is equal to {result} Celsius")
elif menu == "3":
    result = kelvin_to_celsius(float(q))
    print(f"{q} Kelvin is equal to {result} Celsius")
elif menu == "4":
    result = kelvin_to_fahrenheit(float(q))
    print(f"{q} Kelvin is equal to {result} Fahrenheit")
elif menu == "5":
    result = celsius_to_kelvin(float(q))
    print(f"{q} Celsius is equal to {result} Kelvin")
elif menu == "6":
    result = fahrenheit_to_kelvin(float(q))
    print(f"{q} Fahrenheit is equal to {result} Kelvin")
elif menu.lower() == "quit":
    print("Exiting the program.")    
else:
    print("Invalid conversion type. Please enter a valid option.")
    menu = input('''Enter the conversion type (Choose a number): 
             1. C to F, 
             2. F to C, 
             3. K to C, 
             4. K to F, 
             5. C to K, 
             6. F to K 
             or 'quit' to exit: ''')

