
import requests
import pytest


# =================================
# PAGE OBJECT MODEL CLASS
# =================================

class API_Testing:

    def __init__(self, url):
        self.url = url

    # GET METHOD
    def get(self):

        response = requests.get(self.url + "1")

        return response

    # POST METHOD
    def post(self):

        data = {
            "userId": "23csa09",
            "id": 2,
            "title": "API Testing using POST",
            "body": "Post method practice"
        }

        response = requests.post(self.url, json=data)

        return response

    # PUT METHOD
    def put(self):

        data = {
            "userId": "23csa09",
            "id": 2,
            "title": "API Testing using PUT",
            "body": "Put method practice"
        }

        response = requests.put(self.url + "2", json=data)

        return response

    # PATCH METHOD
    def patch(self):

        data = {
            "title": "Patch method successful"
        }

        response = requests.patch(self.url + "2", json=data)

        return response

    # DELETE METHOD
    def delete(self):

        response = requests.delete(self.url + "1")

        return response


# =================================
# CREATE OBJECT
# =================================

api = API_Testing("https://jsonplaceholder.typicode.com/posts/")


# =================================
# PYTEST TEST CASES
# =================================

# GET TEST CASE
def test_get():

    response = api.get()

    assert response.status_code == 200

    print("GET PASSED")
    print(response.json())


# POST TEST CASE
def test_post():

    response = api.post()

    assert response.status_code == 201

    print("POST PASSED")
    print(response.json())


# PUT TEST CASE
def test_put():

    response = api.put()

    assert response.status_code == 200

    print("PUT PASSED")
    print(response.json())


# PATCH TEST CASE
def test_patch():

    response = api.patch()

    assert response.status_code == 200

    print("PATCH PASSED")
    print(response.json())


# DELETE TEST CASE
def test_delete():

    response = api.delete()

    assert response.status_code == 200

    print("DELETE PASSED")
    print(response.text)
