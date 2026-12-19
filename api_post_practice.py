
import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Suspicious Message",
    "body": "You have won 50000 rupees. Click this link immediately.",
    "userId": 1
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)

result = response.json()

print("API Response:")
print(result)

print("Submitted Title:", result["title"])
