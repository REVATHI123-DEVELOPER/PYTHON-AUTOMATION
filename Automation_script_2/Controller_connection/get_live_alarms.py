import requests
import logging
import http.client as http_client

API_URL = 'https://budig-bb-pltapi-01-i.azurewebsites.net'
ENDPOINT = '/api/v1/alarm/createAllAlarmsViewByCriteria'
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY4MjM3NzE0LCJuYmYiOjE3NjgyMzc3MTQsImV4cCI6MTc2ODMyNDQxNCwiYWNyIjoiMSIsImFpbyI6IkFYUUFpLzhhQUFBQXJVY2hvTWpWcnhtTEZDMUd2Wm84TjlxNmdOcW1sR1lQYlJKNDIxYzFPQitRTWZvanNodE1JbmZMdFdFbWt0SVJ1Vkxid2dTdHNGUHArZlJCRzNqMnRoc3FyNUZBUXNEUzVXbzhVZHhlS0ZsZjc1eFJ4V1Q1aE1DdlFNRU1icTBlSkQrWjNOcENEdFJ6Nk9aYXphNUZ0Zz09IiwiYW1yIjpbInB3ZCIsInJzYSIsIm1mYSJdLCJhcHBpZCI6IjBkNWQ2ZDMzLTBhNzQtNDczYy05NzhlLWI0YmY4OTY3ZmM3YyIsImFwcGlkYWNyIjoiMCIsImRldmljZWlkIjoiMGM5ZWE0NGQtYmVkZi00M2Y2LWE1ZDctMjU2ZGU3ODBlZDVmIiwiZmFtaWx5X25hbWUiOiJCcnVuZ2kiLCJnaXZlbl9uYW1lIjoiUmV2YXRoaSIsImlwYWRkciI6IjE4MC4xNTEuNTcuMzQiLCJuYW1lIjoiUmV2YXRoaSBCcnVuZ2kiLCJvaWQiOiJhNTk2MGNjNi01NTk0LTQ5NmUtOWE5Ni1mYjVlNjRlNjVmYmEiLCJvbnByZW1fc2lkIjoiUy0xLTUtMjEtNzI1MzQ1NTQzLTIxMTE2ODc2NTUtNTE1OTY3ODk5LTExNzMyMSIsInJoIjoiMS5BVmNBbzItclhWdzY2RUtTdURLWU4wUGNEY0ZESlFVZTM1eERveFJUSWNyTWxNSGJBTWhYQUEuIiwic2NwIjoiQXBpX1Blcm1pc3Npb25zIENhbGVuZGFycy5SZWFkV3JpdGUgTWFpbGJveFNldHRpbmdzLlJlYWQgUGVvcGxlLlJlYWQuQWxsIFVzZXIuUmVhZCB1c2VyX2ltcGVyc29uYXRpb24iLCJzaWQiOiIwMDEyZjNhOS03NDE4LTVjMzQtNTk2NC1kNDdjN2E1ZTE0OTYiLCJzdWIiOiJUWkZNbXl2Wm9pNDhvMVRTd3hLb2xJLWNrXzk3N3lVTmZjei1GVjk5SW84IiwidGlkIjoiNWRhYjZmYTMtM2E1Yy00MmU4LTkyYjgtMzI5ODM3NDNkYzBkIiwidW5pcXVlX25hbWUiOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXBuIjoicmJydW5naUBidWNrbWFuLmNvbSIsInV0aSI6ImJ6WExBRE5ldGtDS3Z4ZDNXVm9BQUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfZnRkIjoiUnVsTDY4MXdkOFFOUEc4ZlRJRmp2WklEcTE4WVN2ZG9KTmxsUHhpdEdkVUJkWE5sWVhOMExXUnpiWE0ifQ.fFWVofpZPbI1bsx5HE_fDbG56ZufekQXLzx4tVn9TF-4tusLwgvz0KIbDR0IE8Y5DCqu3bJyxNMI4Cl3sbgNaiXcQwuhrCcIMsBhMTGWK9Hd8AVCtDaiJi6Eqy8Ax-Db6_WTOpFTQ9TLhPduaL3wa4zAnfcmXALk1HmZtPFFrHJP4OY5IHBeWkHFi47WjOtgnWF8_aaFys9OR-iAvffJzEQVZxG6qt6K0nTk25ifqKE-sjwIOPCnpUBvNWPSrdUph1mroBH2o9Tz5CfNo32TTtW-CZeQzd6uL4zqA11qy9DDnIl1RYS18DouEX4oHgVwO1GuScB-ibmElKRrGc-XRA'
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
        
if __name__ ==  '__main__':
    try:
        get_live_alarms()
    except Exception as e:
        print("exception cause", str(e))
            