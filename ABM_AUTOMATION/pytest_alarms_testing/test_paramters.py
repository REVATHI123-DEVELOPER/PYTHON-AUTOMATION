import requests
import pytest

def test_pathparamter():
    country = 'India'
    res =  requests.get(f'https://restcountries.com/v2/name/{country}')
    assert res.status_code == 200, 'wrong code'
    print(res.json())
    
def test_queryparamters():
    query_paras = {"page:2"}
    Headers = {
        'Content-Type':'application/json',
        'x-api-key': 'reqres-free-v1'
    }
    res =  requests.get('https://reqres.in/api/users?page=2', headers = Headers,params=query_paras)
    print(res.json())
        