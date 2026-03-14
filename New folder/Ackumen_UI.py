# enabling requests library
import requests
import logging
import http.client as http_client
API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
# print(API_URL)
ENDPOINT = "/api/v1/user/getCurrentUser"
# print(ENDPOINT)
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzYzNjMxMjYzLCJuYmYiOjE3NjM2MzEyNjMsImV4cCI6MTc2MzcxNzk2MywiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQUxsSnNrMzI1NzVVQmRIQ1lmdnVFYWg0eTJXOGJnZWhLQjNySGFXWlMyMk1Qc0NZRXlzMUUvZDlJbGM5WG81MThNV1Z1STNpR0RlRzFMMW1EN2pTeVNRPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiVlVmLU1GNmVlVUc2Q3VWQ2ZFNHNBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJxWkhZQU5zSXR0ZE1yRHV1UGpSUVZQTEltNS1rcl9rVUdaeUw5YS1COG1RQmRYTmxZWE4wTFdSemJYTSJ9.SEtY4IFGt8SSBaDxt4QpFO90Wf_tNlGF-4zk-8uIJSBqgqeK7bKU_spTnL_UVb1aKlAkX-HuiHdHMaeC94cimKQ3smf0imK4thtcq53hh8-o3aKRrm0N62KaVu7PqwCAhoB7iilLhqbv3N-e_r59r75mWH65ajjRj0sHn-W_91s0PxCoSNnqognT-ohgB4sMTvrW5Jl0zD02L0JWC00G23eCt0bZIAXclYrIFlyFXKdhQxJlzYofjCX1lmElgwwpwBQoIU5-8PV3BDjU-h0dlIw0b88E8169LvrTFUl1UaWcLAL8AdxbO8sPY2viRe2Psv0hW0Zjme7T0Xsg5qKDSQ'
# print(API_TOKEN)

def get_current_user():
    logging.info("URL logging")
    url = API_URL + ENDPOINT
    logging.info("Info logging")
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }
    # logging.info(headers)
    try:
        response =  requests.get(url, headers=headers)
        if response.status_code == 200:
            print("success")
            print(response.status_code)
        else:
            print(response.text)
        response.raise_for_status()
    except requests.exceptions.HTTPError as err:
        print(err)
    except requests.exceptions.RequestException as err:
        print(err)
    
    # headers requesting
    # print(response.request.headers)
    print(response.request.body)
    response.raise_for_status()

http_client.HTTPConnection.debuglevel =  1
# if the http connection is ahppened then it will give 200 as status 
logging.basicConfig(level=logging.DEBUG)

if __name__ == "__main__":
    # try-> exception handling concept which we will provide whole code such that 
    try:
        
        # ifthere is error arising in the function, we will put this code into try blcok
        get_current_user()
        # except block will take over the exception will be there-> handle he exception here
    except Exception as e:
        # we will prin the error
        print("Error:", str(e))
