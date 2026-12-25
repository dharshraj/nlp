import re

emails = [
    "student@gmail.com",
    "user123@yahoo.com",
    "invalid-email@",
    "admin@company"
]

pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

for email in emails:
    if re.match(pattern, email):
        print(email, "- Valid Email Address")
    else:
        print(email, "- Invalid Email Address")
