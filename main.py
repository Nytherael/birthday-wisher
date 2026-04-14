import datetime as dt
import os, random, pandas, smtplib

LETTER_DIR = "letter_templates/"
EMAIL = "your-email-here"
PASSWORD = "smtplib-password-here" # Get from your email provider

now = dt.datetime.now()
today = (now.month, now.day)

data = pandas.read_csv("birthdays.csv")

birthdays_dict = {(data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()}

if today in birthdays_dict:
    birthday_person = birthdays_dict[today]
    with open(LETTER_DIR+random.choice(os.listdir(LETTER_DIR)), "r") as birthday_file:
        file = birthday_file.read()
        cleaned_file = file.strip().replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(EMAIL, PASSWORD)
        connection.sendmail(from_addr=EMAIL,
                            to_addrs=EMAIL,
                            msg="Subject:Happy Birthday\n\n"
                            f"{cleaned_file}")




