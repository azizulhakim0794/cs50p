# python3 seasons.py

from datetime import datetime, date
import inflect
import sys

    

def get_datetime():
    date_of_birth = input("Date of Birth: ")
    try:
        datetime.strptime(date_of_birth, "%Y-%m-%d")
        return date_of_birth.split("-")
    except ValueError:
        sys.exit("Invalid date")
        

def main():
    w = inflect.engine()
    year, month ,day = get_datetime()
    birth_day_date = date(int(year), int(month), int(day))

    total_days = date.today() - birth_day_date
    total_days = int(str(total_days).replace("days, 0:00:00", ""))

    total_minutes = total_days*24*60

    textize_minutes = w.number_to_words(total_minutes, andword="").capitalize() + " minutes"

    print(textize_minutes)



if __name__ == "__main__":
    main()