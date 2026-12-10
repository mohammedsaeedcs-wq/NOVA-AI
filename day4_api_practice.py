
import requests

# GET: Receive user data
get_url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(get_url)

print("GET STATUS:", response.status_code)

user = response.json()

print("User Name:", user["name"])
print("User Email:", user["email"])
print("Company:", user["company"]["name"])

print("------------------------")

# POST: Send a message
post_url = "https://jsonplaceholder.typicode.com/posts"

message = {
    "userId": 1,
    "title": "Hello NØVA",
    "body": "My first message from NØVA"
}

post_response = requests.post(post_url, json=message)

print("POST STATUS:", post_response.status_code)
print("Server Response:", post_response.json())
