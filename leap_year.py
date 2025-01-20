year = int(input("Enter a Year: "))

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"Given {year} year is a leap year.")
        else:
            print(f"Given {year} year isn't a leap year.")
    else:
        print(f"Given {year} year is a leap year.")
else:
    print(f"Given {year} year isn't a leap year.")
