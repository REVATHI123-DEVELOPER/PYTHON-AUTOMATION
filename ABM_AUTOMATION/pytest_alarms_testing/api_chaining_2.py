import requests
import json
from faker import Faker
import pytest

fake = Faker()

class TestChainingAPIs:
    user_id = None
    
    
    @pytest.mark.dependency(name='create_post')
    def test_create_post(self):
        url = "https://jsonplaceholder.typicode.com/posts"
        data = {
            "title": fake.sentence(),
            "body": fake.text(),
            "userId": 1
        }

        res = requests.post(url, json=data, headers={"Content-Type": "application/json"})

        # jsonplaceholder returns 201 Created
        assert res.status_code == 201, f"Unexpected status code: {res.status_code}"

        response_json = res.json()
        print("\nCreate Response:\n", json.dumps(response_json, indent=4))

        # Save the id for chaining
        TestChainingAPIs.user_id = response_json["id"]
        assert TestChainingAPIs.user_id, "Post ID not returned"

    @pytest.mark.dependency(depends=['create_post'])
    def test_get_post(self):
        assert TestChainingAPIs.user_id, "No post ID available from create step"
        url = f"https://jsonplaceholder.typicode.com/posts/{TestChainingAPIs.user_id}"

        res = requests.get(url)
        assert res.status_code == 200, f"Unexpected status code: {res.status_code}"

        response_json = res.json()
        print("\nGet Response:\n", json.dumps(response_json, indent=4))
        assert str(response_json["id"]) == str(TestChainingAPIs.user_id)

    @pytest.mark.dependency(depends=['create_post','target_get_post'])
    def test_delete_post(self):
        assert TestChainingAPIs.user_id, "No post ID available from create step"
        url = f"https://jsonplaceholder.typicode.com/posts/{TestChainingAPIs.user_id}"

        res = requests.delete(url)
        # jsonplaceholder returns 200 or 204 for delete
        assert res.status_code in [200, 204], f"Unexpected status code: {res.status_code}"

        print("\nDelete Response:\n", res.status_code)

