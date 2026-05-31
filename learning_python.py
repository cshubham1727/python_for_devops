import requests
url = "https://server.example.com/todo/1"
response = requests.get(url=url).json()
