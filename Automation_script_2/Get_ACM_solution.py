import requests
import logging
import http.client as http_client


API_URL  = 'https://bigbangapi-staging-app.azurewebsites.net'
ENDPOINT = '/api/v1/application/getApplications'
api_token = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY5NTIwMjM5LCJuYmYiOjE3Njk1MjAyMzksImV4cCI6MTc2OTYwNjkzOSwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhiQUFBQTlNT1kxMElJSHphU2NLMERuUkVWeDlwQ2pBRVAvUFgyUFFLVnJJYkg1bmdSVTdsNEtZa2M2NU9vZFNrNkJERGgyazQySzA4MGV2V3BKV2ZDODZoeG53PT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTM2OGRhLTA1YmYtYzEwNy03OGM4LTI0YmNhYjM0MmJmMyIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiQzNfZnViLWp5RU9idTBXaVFTQUlBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJkWnpsbWpRWDdsRVRqWWI2d3JqMlNUYVhPdjRDYnFYbzkxblRRMVV4dzNJQmRYTmxZWE4wTFdSemJYTSJ9.FyEOcI1Oc5H5EeU3pUwFJILmjHG-6SOeqnKSZk9rfrFODlpOE0AndAnDLBNkJGCexIBhqwpS2_mL5Whxaas9zGkFOX-9HGV5EcAmjgTCDKKkNKcx9yB0ajcC0NOha3Us3rCpkfb7j3slLPaKd42uIWieqHWkbgOsehF9f52QUNIhivfgta4PVGmllTs0cC8Gu3e6gE4NMq1IwoQjNQiKKuGSW1MLbgq75pMR8FZfR10_pSB-cgaYZ4Gez0DorPLa5CSY3xKS5eljUd8l3eP7nvFxvoPFAs-PBJnpQL9IlAbwW5ZkyjgrNgx28abqa3EG0a4Xm0YrsJyqHHVB9ndMyQ'
http_client.HTTPConnection.debuglevel = 1
logging.basicConfig(level=logging.DEBUG)

def get_acm_solution():
    url = API_URL + ENDPOINT
    headers = {
        'Authorization':f'Bearer {api_token}',
        'Content-Type': 'application/json'
    }
    
    try:
        response= requests.get(url, headers= headers)
        logging.debug(f"Request Url: {url}")
        logging.debug(f"Response code: {response.status_code}")
        
        
        # if response.status_code == 200:
        #     print("success")
        #     print(response.status_code)
            
        #     applications =  response.json()
            
        #     print("loop through every application")
        #     for app in applications:
        #         # if 'Ackumen Cooling Management' in app['name']:
        #         #     print("--------ACM Solution found---------------")
        #         #     print("ID: " ,app["id"])
        #         #     print("name", app["name"])
        #         #     print("generic name",app["genericName"])
        #         #     print("commonName", app["commonName"])
        #         #     print("sitesurvey",app["siteSurvey"])
        #         #     print("systemGroupSurvey",app['systemGroupSurvey'])
        #         #     print("isScc", app['isScc'])
        #         #     print("isroutedashboard",app['isRouteDashboard'])
        #         #     print('sortorder', app['sortOrder'])
                    
                    
        if response.status_code == 200:
            applications =  response.json()
            for app in applications:
                if app.get('name') == 'Ackumen Cooling Management':
                    return app
            return None
                
        else:
            print("error message")
            print(response.text)
                
            # if i want i can access the requests meta data as well
        print("request the metadata")
        print("headers", response.request.headers)
        print("body", response.request.body)
            
        response.raise_for_status()
            
    except requests.exceptions.HTTPError as http_err:
        print("Http error", http_err)
    except requests.exceptions.RequestException as req_err:
        print("request error occured", req_err)
        
if __name__ == "__main__":
    try:
        get_acm_solution()
    except Exception as e:
        print("unhandled error", str(e))
            