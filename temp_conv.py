temp = float(input("Enter the temperature: "))

unit = input("Enter the unit (C/F): ").strip().upper()  # Normalize input

if unit == 'C':
    fahrenheit = (temp * 9 / 5) + 32
    print(f"The temperature in Fahrenheit is {fahrenheit}F.")
elif unit == 'F':
    celsius = (temp - 32) * 5 / 9
    print(f"The temperature in Celsius is {celsius}C.")
else:
    print("Invalid unit.")