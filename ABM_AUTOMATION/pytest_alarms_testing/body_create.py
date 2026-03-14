# probabalu lets say ther eis an dictionary -> needs to convert into  json -> that needs to be done in an tw ays 
# 1.json -> by theuser by pasisng the data 
# 2.json-> pssingg the data as an paramter whch sis the dictioanry

# from dataclass import dataclass
# @dataclass
import json
import requests

student_id = None
base_url = 'http://localhost:5000/students'
request_headers = {'content-type': 'application/json'}

req_body = {
    'name': 'scott',
    'location': 'france',
    'phone': '123456',
    'courses': ['c++', 'python']
}

def test_create_student():
    # @dataclass
    class student:
        # name: str,
        # location:str,
        # phone:str,
        # courses: list
        def __init__(self, name, location, phone, courses):
            self.name = name,
            self.location =  location,
            self.phone = phone,
            self.courses =courses
            
    stu = student("sukrithi",'japan', 143243253,'python')
    request_body = stu.__dict__
            
            
    global student_id
    res = requests.post(base_url, data =json.dumps(req_body), headers=request_headers)
    # res = requests.post(base_url, headers=request_headers, data=json.dumps(req_body))
    assert res.status_code == 201, "Status code is not 201"
    response_body = res.json()
    assert response_body['name'] == "scott", 'wrong code'
    assert response_body['location'] == 'france', 'wrong code'
    assert response_body['phone'] == '123456'
    assert response_body['courses'][0] ==  'c++', 'wrong code'
    assert response_body['courses'][1] == 'python', 'wrong code'
    # student_id = response_body['id']
    # print(response_body.json())
    
    
def detete_data(self):
    res = requests.delete(f'{base_url }/{student_id}')
    assert res.status_code == 200, 'wrong code'
    print(res.json())
    print('student deleted')
    
    # response_body = res.json()
    # assert response_body["name"] == "scott"




# api is completely designed a way that it cna reads only json data

