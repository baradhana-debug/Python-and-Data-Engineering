import csv
import json
import requests
import os
from dotenv import load_dotenv

employees = []
with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for emp in reader:
        employees.append(emp)
print("Employees loaded successfully!")

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully!")

high_earners = []

for emp in employees:
    if int(emp["salary"]) > 50000:
        high_earners.append(emp)

with open("high_earners.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "department", "salary", "city"]
    )
    writer.writeheader()
    writer.writerows(high_earners)
print("high_earners.csv created successfully!")

load_dotenv()
API_KEY = os.getenv("API_KEY")
print("API Key loaded:", API_KEY is not None)

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()
    print("\nFirst 3 Users:")
    for user in users[:3]:
        print("ID:", user.get("id"))
        print("Name:", user.get("name"))
        print("Email:", user.get("email"))
        print("-------------------")
except requests.exceptions.Timeout:
    print("Error: Request timed out!")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed!")
except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

url = "https://jsonplaceholder.typicode.com/users/9999"
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    print(response.json())
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.HTTPError:
    print("404 Error: User not found")

url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()
    user_details = []
    for user in users:
        details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }
        user_details.append(details)
    with open("users.json", "w") as file:
        json.dump(user_details, file, indent=4)
    print("users.json created successfully!")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.HTTPError:
    print("HTTP error")
