import json
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
response.raise_for_status()  # Checks if the API request succeeded

users = response.json()

# Filter first 5 users with name, email, and city
filtered_users = []
for user in users[:5]:
    user_info = {
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"]
    }
    filtered_users.append(user_info)
    print(f"Name: {user_info['name']} | Email: {user_info['email']} | City: {user_info['city']}")

# Save filtered data to users.json
with open("users.json", "w", encoding="utf-8") as file:
    json.dump(filtered_users, file, indent=4)

print("\nSaved first 5 users to users.json successfully!")
