import requests

url = 'https://dummyjson.com/auth/login'

payload = {
    "username": "emilys",
    "password": "emilyspass"
}

response = requests.post(url,payload)

print(response.status_code)
print(response.json())
