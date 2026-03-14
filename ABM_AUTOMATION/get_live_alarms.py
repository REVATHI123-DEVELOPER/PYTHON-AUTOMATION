import requests
import logging
import http.client as http_client

API_URL = 'https://budig-bb-pltapi-01-i.azurewebsites.net'
ENDPOINT = '/api/v1/alarm/createAllAlarmsViewByCriteria'
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY3MTc2MDM2LCJuYmYiOjE3NjcxNzYwMzYsImV4cCI6MTc2NzI2MjczNiwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQVdqRjdPVGVIS1BYaDF3ODlML2RZeFJhV0kwdUhPUWJLa0VDcXVlU2MyVXhOZGp4aVlvOGlCRUlDZmZPWVBXRW9kSjZuTHlWUURWRXRRUy9iYmhlWS9nPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiX0NYcWsxVDVaMG1velBQNGtVLVRBUSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJvV2I3aU9FcWxBLXJzUkFBdGpwSFlCeDAzZVRuWWJCNmFBYmRQME1rN1dZQmRYTnpiM1YwYUMxa2MyMXoifQ.JXG3t83XkQ7hK9j-7IJCcD352WoJ9d3UznxF0SrGcqqNexaS-gyVHMsMwNNvwQvX9_WMChtXJYuednFBxAJRThKIuQTvKQ1O6RXltUXUnvZsnqTfoj8geK40xCgeAl6rTZEDiBQVHQZE2McLNlH5Q4Io0IJI4lr-Tzudk4ppYYXNKihph8lvTB_KLJMvnB_m99vDp6YioUCy6KiuBMZ3z_OokPxy6sbwe2Gt262SMpVEDRDrUvchApQYTvYgc0ExuWY9oinHyau6nCEWq9z0QVwGn9y5D4dLUSam8Twv7RIA8TNd1V3T1A2Xvo_oEVD-6OOnTo8L3xHYJTS3A4CLPg'
# enable http logging
http_client.HTTPConnection.debuglevel = 1
logging.basicConfig(level = logging.DEBUG)

# get the alarms live page data
def get_live_alarms():
    url =  API_URL + ENDPOINT
    headers =  {
        'Authorization': f'Bearer {API_TOKEN}',
        'Content-Type':'application/json'
    }
    
    payload = {
    "statusFilter": [],
    "progressFilter": [],
    "criticalityFilter": [],
    "applicationsFilter": [1],
    "accountsFilter": [],
    "plantsFilter": [45454],
    "componentsFilter": [272508],
    "fromDate": "",
    "toDate": "",
    "uiView": None,
    "pagination": {"page": 1, "pageSize": 50}   # <-- add this
}
    
    try:
        response = requests.post(url,headers=headers, json=payload)
        logging.debug(f"request url: {url}")
        logging.debug(f"response status: {response.status_code}")
        
        if response.status_code == 200:
            print('success')
            print('status code', response.status_code)
            
            data = response.json()
            alarms = data.get("responseData", [])
            occurance_count = {}
            
            for alarm in alarms:
                alarm_id =  alarm.get("alarmId")
                if alarm_id:
                    occurance_count[alarm_id] = occurance_count.get(alarm_id, 0) + 1
                    
            
            # this will give how many alarms are in active state

            
            print('----alarms data-----')
            for alarm in data.get('responseData',[]):
                # this will validates the alarm status and then the alarm id okay 
                if alarm.get("statusName") == 'Active' and alarm.get("statusId") == 0:
                    print('-----------Alarm----------')
                    print('Id', alarm['alarmId'])
                    print('total alarms count', len(alarms))
                    print('occurance count', occurance_count.get(alarm['alarmId'], 0))
                    # print("Alarm number", alarm['alarmNumber'])
                    # print("Alarm Name:", alarm["alarmName"])
                    # print("Criticality:", alarm["criticalityType"])
                    # print("Site:", alarm["siteName"])
                    # print("System:", alarm["systemName"])
                    # print("Application:", alarm["applicationName"])
                    # print("Status:", alarm["statusName"])
                    # print("Assigned To:", alarm["assignedTo"])
                    # print("IL Support:", alarm["ilSupport"])
                    # print("Controller:", alarm["controller"])
                    # print("Triggered Time:", alarm["triggeredTime"])
                    # print("Alarm Value:", alarm.get("alarmValue"))
                    # print('---------------')
                    # this is the records of alarms
                    # print("Total records", data.get("totalRecords"))
                    # this are the length of the alarms responsedata that means aarms count
                    # even though the ccount of the alamrs is 24  based on hthe pagination it will take only 1 page alarms as per the backedn api reposnse
                    # print("total alarms count", len(data.get('responseData', []))) 
            return alarms, occurance_count

        
        else:
            print("error message")
            print(response.text)
            # print("Total records", data.get("totalRecords"))
            # print("total alarms count", len(data.get('responseData', [])))
            
    except requests.exceptions.HTTPError as http_err:
        print(http_err)
    except requests.exceptions.RequestException as req_err:
        print(req_err)
      
      
# i can use an data structure here  
if __name__ ==  '__main__':
    try:
        get_live_alarms()
    except Exception as e:
        print("exception cause", str(e))
            