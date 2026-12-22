from datetime import datetime
from dateutil.relativedelta import relativedelta

def calculate_age(): 
    dob_input = input("Enter your Date of Birth (DD-MM-YYYY): ")
    try:
        dob = datetime.strptime(dob_input, "%d-%m-%Y").date()
        today = datetime.today().date()
        if dob > today:
            print("Error: DOB can't be in the future!")
            return
        diff = relativedelta(today, dob)
        print("\n" + "="*35)
        print("     AGE CALCULATOR RESULT")
        print("="*35)
        print(f" DOB          : {dob.strftime('%d %B %Y')}")
        print(f" Today        : {today.strftime('%d %B %Y')}")
        print("-"*35)
        print(f" Your Age     : {diff.years} Years, {diff.months} Months, {diff.days} Days")
        print("="*35)
        next_bday = dob + relativedelta(year=today.year)
        if next_bday < today:
            next_bday = dob + relativedelta(year=today.year + 1)
        days_left = (next_bday - today).days
        print(f" Next Birthday: {next_bday.strftime('%d %B')} - {days_left} days left 🎂")
    except ValueError:
        print("Invalid format! Use DD-MM-YYYY")

calculate_age()
