import re

mobile_pattern = r'^[6-9][0-9]{9}$'
customer_pattern = r'^CUST[0-9]{4}$'

inputs = [
    ("9876543210", mobile_pattern, "Mobile Number"),
    ("5123456789", mobile_pattern, "Mobile Number"),
    ("CUST1025", customer_pattern, "Customer ID"),
    ("CUST123", customer_pattern, "Customer ID")
]

for value, pattern, label in inputs:
    if re.match(pattern, value):
        print(value, "- Valid", label)
    else:
        print(value, "- Invalid", label)
