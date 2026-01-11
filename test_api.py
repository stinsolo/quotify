import requests

url = "https://api.quotable.io/random"

response = requests.get(url, verify=False)

print(response.status_code)
print(response.json())