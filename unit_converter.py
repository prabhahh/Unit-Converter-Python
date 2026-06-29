print("===== Unit Converter =====")

print("1. Kilometers to Miles")
print("2. Miles to Kilometers")
print("3. Celsius to Fahrenheit")
print("4. Fahrenheit to Celsius")
print("5. Kilograms to Pounds")
print("6. Pounds to Kilograms")

choice = int(input("Choose an option: "))

if choice == 1:
    km = float(input("Enter kilometers: "))
    miles = km * 0.621371
    print("Miles:", miles)

elif choice == 2:
    miles = float(input("Enter miles: "))
    km = miles / 0.621371
    print("Kilometers:", km)

elif choice == 3:
    celsius = float(input("Enter Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Fahrenheit:", fahrenheit)

elif choice == 4:
    fahrenheit = float(input("Enter Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print("Celsius:", celsius)

elif choice == 5:
    kg = float(input("Enter kilograms: "))
    pounds = kg * 2.20462
    print("Pounds:", pounds)

elif choice == 6:
    pounds = float(input("Enter pounds: "))
    kg = pounds / 2.20462
    print("Kilograms:", kg)

else:
    print("Invalid option")