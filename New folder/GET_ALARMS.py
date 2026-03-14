import requests

API_URL = "https://bigbangapi-staging-app.azurewebsites.net"
ENDPOINT = "/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId"
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY1NTQ0ODM4LCJuYmYiOjE3NjU1NDQ4MzgsImV4cCI6MTc2NTYzMTUzOCwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQWdRRVpqM1ZNbG0rNjd2U1pDYkg0eG02TWxVaGY3Y1A4aDVRR3JXYm93TVRkdU45dnN4RE05OVppc0Z1N1lOT2c5bnlLSEJmaEVRZWxIaktNOUwwTHVBPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgwLjE1MS41Ny4zNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiRFZoUnhXN0E4ay1uWDFvNnNWUVJBQSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJSS2owRDRRNmM0Mm9KdWVDcnY3bjZXZkItYlpId2drMHVjLTdGUTlUZU9jQmRYTnViM0owYUMxa2MyMXoifQ.pG_z_fcXQBRNnUPn589LuJkOLKYoS3CXMcS_TQmTCqxkMpSmxNYE33JMmTJ_I6FpfcwaKqkmpBHu9EkT09kzJUt3947dJiTlbFvIeM-_8txYpR7uNAkn48BUx94RX8x_slzutk4lsP5t2qPcHpDwqqm6foyJB0e0S0VruTSN-e-PIF3kTWAWIRpK7nz7nHc3hTqSn9rFNmFVjY08ADnEjSJllin9jQwuWhLOCr4gHhof0j9E_yyqHhWjmdg7qzfqvXoKrDMq57nW1lZzeaMZoOfP1GbREtNrFgFLwi6szj-nXpSA_tBzljmKEOd_TZO7puVG0KI1K_48En7--UWwPg'
# for each evry controller there will be an decide id associated with it -> 
# but we will have an lot of alarms to differntiate thate all alarms wil get one device id
#then i have to connect the url and endpoint
# i a posting the data-> payload requires-> pagination will be taken
# we will limit the no of pages that can accessesd per get request-> suppose per page 2 -> i want 20 entries only
# this data will be in payload-> jsn-? this json willl post 
# if there are any excetion will get then this will take it as response.code, resposne.text
# if tehr eare nay excepions are ther edor an particularrewuesy -> thenwe can take raose_for status
 


def get_alarm_configurations(device_id: int):
    """Fetch alarm configurations for a given deviceId."""
    url = API_URL + ENDPOINT 
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "deviceId": device_id,  
        "pagination": {"page": 1, "pageSize": 50}
    }

    response = requests.post(url, headers=headers, json=payload)
    print("Alarm Config Status:", response.status_code)
    print("Raw Response:", response.text)  
    response.raise_for_status()
    data = response.json()

    alarms = data.get("responseData", [])
    # this alarms data will be in json dat-> once we apply thedictionary it will get conevrted tinnto dictionary
    # thewehave to looop around each and every alarms -> we have to extract the details that we wnat -> alarmid, alarmname and the paramtercode, an d at the end threhld vaue, and then others as wekk
    if not alarms:
        print("No alarms are found for this ")
    else:
        print(f" Found {len(alarms)} alarm configurations:\n")
        for alarm in alarms:
            print(f"Alarm ID: {alarm.get('id')}")
            print(f"Name: {alarm.get('alarmName')}")
            # print(f"Parameter: {alarm.get('parameterCode')}")
            print(f"status: {alarm.get('status')}")
            # print(f"Criticality: {alarm.get('criticalityType')}")
            print("-" * 40)

if __name__ == "__main__":
    # pass the device id
    # so here we will pass an devide i into an the fucnction such yat yjis data will eget extracted from the alarms
    get_alarm_configurations(4970)
