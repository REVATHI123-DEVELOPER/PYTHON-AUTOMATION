import requests
import pytest

class TestAuthentication:
    def test_basic_auth(self):
       res=  requests.get('https://postman-echo.com/basic-auth',auth = ('postman','password'))
       assert res.status_code == 200, 'wrong status code'
       data = res.json()
       print(data)
       
        