# import requests
# # which will have an encrypted format of information
# from requests.auth import HTTPDigestAuth


# class Testauthetication:
#     def test_digest_authetication(self):
#         res = requests.get('https://postman-echo.com/digest-auth')
#         assert res.status_code  == 200, 'wrong status code'
#         data = res.json()
#         print(data)
        
        
#     def test_bearer_token_auth(self):
#         bearer_token = 'ghp_5awmw'
#         request_headers = {
#             'authorization: f'bearer{bearer_token}'
#             res = requests.get('url', headers= request_headers)
#         }
        
#     def test_auth_api(self):
#         params = {
#             'q':'chennai',
#             'appid':'3566376765776'
#         }
#         res = requests.get('url',params=params)
#         assert res.response_code == 200, 'wrong code'
#         print(res.json)
        
#     access_token = None
        
#     def generate_token():
#         global access_token
#         client_id = ''
#         client_secret = ''
#         token_url = ''
#         headers = {
#             contrnt_type=  ''
#         }  
#         form_data = {
#             'granttype':'client_credentials',
#             'clientid': clientid,
#             'clientserver':client_secret
#         }  
#         requests.post(token_url, data=form_data, heades=headers)
#         assert res.response_code == 200, 'wrong status code'
#         print(res.json())
#         access_token = print(res.json()['access_token'])
        
# generate_token()

#     def testoauthspotifyapi:
#         def test_get_arjith_singh_pe_(self):
#             assert access_token 'tokn not generated'
#             headers = {
#                 'authorization':f{bearer}{access_token}
#             }
            
#             res = requests.get('url',headers=headers, parms = headers)
#             assert res.status_code == 200, 'wromg code'
#             print(res.json())

from flask import Flask, jsonify, request
import json

app = Flask(__name__)

with open("students.json") as f:
    data = json.load(f)

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(data)

@app.route("/students", methods=["POST"])
def create_student():
    new_student = request.get_json()   # read JSON body
    new_id =  str(len(data['students']) + 1)
    new_student['id'] = new_id
    
    data["students"].append(new_student)  # add to list
    return jsonify(new_student), 201   # return created student with 201 status

    

if __name__ == "__main__":
    app.run(debug=True, port=5000)