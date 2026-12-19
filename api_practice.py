
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

print("API Response:")
print(data)

print("Post Title:", data["title"])
