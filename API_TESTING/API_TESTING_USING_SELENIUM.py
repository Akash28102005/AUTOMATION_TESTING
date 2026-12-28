
import requests

url = "https://jsonplaceholder.typicode.com/posts/"


# GET METHOD
response = requests.get(url + "1")

print("\n--- GET METHOD ---")
print(response.status_code)
print(response.json())


# POST METHOD
data = {
    "userId": "23csa09",
    "id": 2,
    "title": "API Testing using POST",
    "body": "Post method practice"
}

response = requests.post(url, json=data)

print("\n--- POST METHOD ---")
print(response.status_code)
print(response.json())


# PUT METHOD
data = {
    "userId": "23csa09",
    "id": 2,
    "title": "API Testing using PUT",
    "body": "Put method practice"
}

response = requests.put(url + "2", json=data)

print("\n--- PUT METHOD ---")
print(response.status_code)
print(response.json())


# PATCH METHOD
data = {
    "title": "Patch method successful"
}

response = requests.patch(url + "2", json=data)

print("\n--- PATCH METHOD ---")
print(response.status_code)
print(response.json())


# DELETE METHOD
response = requests.delete(url + "1")

print("\n--- DELETE METHOD ---")
print(response.status_code)
print(response.text)
