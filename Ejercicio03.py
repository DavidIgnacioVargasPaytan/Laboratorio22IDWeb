import requests

r = requests.get("https://httpbin.org/get")
data = r.json()

print("IP Origen:", data.get("origin"))
print("Headers:", data.get("headers"))
print("Args:", data.get("args"))