
import requests


class API_Testing:

    def __init__(self, url):
        self.url = url

    # GET METHOD
    def get(self):

        response = requests.get(self.url + "1")

        assert response.status_code == 200

        print("GET PASSED")
        print(response.json())


    # POST METHOD
    def post(self):

        data = {
            "userId": "23csa09",
            "id": 2,
            "title": "API Testing using POST",
            "body": "Post method practice"
        }

        response = requests.post(self.url, json=data)

        assert response.status_code == 201

        print("POST PASSED")
        print(response.json())


    # PUT METHOD
    def put(self):

        data = {
            "userId": "23csa09",
            "id": 2,
            "title": "API Testing using PUT",
            "body": "Put method practice"
        }

        response = requests.put(self.url + "2", json=data)

        assert response.status_code == 200

        print("PUT PASSED")
        print(response.json())


    # PATCH METHOD
    def patch(self):

        data = {
            "title": "Patch method successful"
        }

        response = requests.patch(self.url + "2", json=data)

        assert response.status_code == 200

        print("PATCH PASSED")
        print(response.json())


    # DELETE METHOD
    def delete(self):

        response = requests.delete(self.url + "1")

        assert response.status_code == 200

        print("DELETE PASSED")


# CREATE OBJECT
api = API_Testing("https://jsonplaceholder.typicode.com/posts/")


# CALL METHODS
api.get()
api.post()
api.put()
api.patch()
api.delete()
