menu = ''' What would you like to convert?
1. Km to Miles
2. Miles to Km
3. Kg to Lbs
4. Lbs to Kg
5. Celsius to Fahrenheit
6. Fahrenheit to Celsius
7. Exit '''
print(menu)
choice = int(input("Please select a number between 1 and 7: "))
if choice == 1:
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print(f"{km} km is equal to {miles} miles.")
if choice == 2:
    miles = float(input("Enter distance in miles: "))
    km = miles / 0.621371
    print(f"{miles} miles is equal to {km} km.")        
if choice == 3:
    kg = float(input("Enter weight in kilograms: "))
    lbs = kg * 2.20462
    print(f"{kg} kg is equal to {lbs} lbs.")   
if choice == 4:
    lbs = float(input("Enter weight in pounds: "))
    kg = lbs / 2.20462
    print(f"{lbs} lbs is equal to {kg} kg.")
if choice == 5:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit}°F.")   
if choice == 6:
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F is equal to {celsius}°C.")
if choice == 7:
    print("Exiting the program.")
if choice < 1 or choice > 7:
    print("Invalid choice. Please select a number between 1 and 7.")    