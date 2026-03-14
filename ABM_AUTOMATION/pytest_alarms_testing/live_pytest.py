import requests
import json
from api_code_drive import  read_json_data
from api_code_drive import read_csv_data
import pytest
import faker

class Test_api:
    BASE_API_URL = 'https://budig-bb-pltapi-01-i.azurewebsites.net/'
    END_POINT = 'api/v1/alarm/createAllAlarmsViewByCriteria'
    AUTH_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY4NDY5Mjg5LCJuYmYiOjE3Njg0NjkyODksImV4cCI6MTc2ODU1NTk4OSwiYWNyIjoiMSIsImFpbyI6IkFYUUFpLzhiQUFBQXZwN21Ya2hhb3NZYjd1ckt2K2dpaGcyUGZiTUFaTlVtaDB6TkRQajdxMi90V3p0RVcxN0llQWdodVdud3ZLWW5TK2ZOcmZ6YVBycHIzN002WDVISlc0aTZaRCs4Sjd1cUNEb3BXZ2J5OVI0cSswUnRjbXBGTGxOeW9sSWNWR2V4MmltQjZzVnF0R2ZmRkxBbGJhcTZhQT09IiwiYW1yIjpbInB3ZCIsInJzYSIsIm1mYSJdLCJhcHBpZCI6IjBkNWQ2ZDMzLTBhNzQtNDczYy05NzhlLWI0YmY4OTY3ZmM3YyIsImFwcGlkYWNyIjoiMCIsImRldmljZWlkIjoiMGM5ZWE0NGQtYmVkZi00M2Y2LWE1ZDctMjU2ZGU3ODBlZDVmIiwiZmFtaWx5X25hbWUiOiJCcnVuZ2kiLCJnaXZlbl9uYW1lIjoiUmV2YXRoaSIsImlwYWRkciI6IjI0MDY6NzQwMDpjODphMzE5OmM0ZGE6NmVhMjo2MDZjOmUwNjMiLCJuYW1lIjoiUmV2YXRoaSBCcnVuZ2kiLCJvaWQiOiJhNTk2MGNjNi01NTk0LTQ5NmUtOWE5Ni1mYjVlNjRlNjVmYmEiLCJvbnByZW1fc2lkIjoiUy0xLTUtMjEtNzI1MzQ1NTQzLTIxMTE2ODc2NTUtNTE1OTY3ODk5LTExNzMyMSIsInJoIjoiMS5BVmNBbzItclhWdzY2RUtTdURLWU4wUGNEY0ZESlFVZTM1eERveFJUSWNyTWxNSGJBTWhYQUEuIiwic2NwIjoiQXBpX1Blcm1pc3Npb25zIENhbGVuZGFycy5SZWFkV3JpdGUgTWFpbGJveFNldHRpbmdzLlJlYWQgUGVvcGxlLlJlYWQuQWxsIFVzZXIuUmVhZCB1c2VyX2ltcGVyc29uYXRpb24iLCJzaWQiOiIwMDEyZjNhOS03NDE4LTVjMzQtNTk2NC1kNDdjN2E1ZTE0OTYiLCJzdWIiOiJUWkZNbXl2Wm9pNDhvMVRTd3hLb2xJLWNrXzk3N3lVTmZjei1GVjk5SW84IiwidGlkIjoiNWRhYjZmYTMtM2E1Yy00MmU4LTkyYjgtMzI5ODM3NDNkYzBkIiwidW5pcXVlX25hbWUiOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXBuIjoicmJydW5naUBidWNrbWFuLmNvbSIsInV0aSI6Ik5JandaY0NfSkVXMHJaNEVGNUlIQUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfZnRkIjoicGVSSE1HMFJxY29udzR4ZWtxSHRDejFXNGxJdld0RnpKdk5iZ193am15OEJkWE51YjNKMGFDMWtjMjF6In0.Per9v-LSPAezO_5OzaJrL8Ig9BZaXpvG3_di-B84jjX2OPcPR7UhczY6tlcX1vukmt05Zu3GAvORIxxD009K5yUv2-lNBfU_gQ2iMFmZLcw6jsWhbGotGVIZazDhIh0fpItpzRENQynFaepyI4ztxJN_Y6H7UNWf_SQsfQPtHHYTnf0i2FEA2PvUVJvEsYlitmqrFqgWaV0iR9vE85uVTbuq-YGUEiKCkVP_OpJm0EMhw8sJdDkYW2AKUqfDBWdllsZQ3ucayamBF81QYC6bOSfBiH0lYz8usqlkIeqX4S8Ac9LQJLTwFrA_8nyBalS5jT7TFrgEEdtNTYSb1c519A'
    
    def test_api_requests(self):
        url = self.BASE_API_URL + self.END_POINT
        
        headers = {
            'Authorization':f"Bearer {self.AUTH_TOKEN}",
            'Content-Type':'application/json'
        }
        payload = {"statusFilter":[],"progressFilter":[],"criticalityFilter":[],"applicationsFilter":[8],"accountsFilter":[],"plantsFilter":[169],"componentsFilter":[275092],"fromDate":"","toDate":"","uiView":None}
        
        res = requests.post(url,headers=headers,data=json.dumps(payload))
        
        assert res.status_code == 200, f'wrong status code: {res.status_code}'
        print(res.json())
        
  
# @pytest.mark.parametrize('alarms_data',read_json_data('C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\ABM_AUTOMATION\pytest_alarms_testing'))
# def test_with_json_data(alarms_data):
#     test_api_requests(])

alarms = read_json_data(
    r'C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\ABM_AUTOMATION\pytest_alarms_testing\response.json'
)


@pytest.mark.parametrize('alarm', alarms)
def test_alarm_has_required_fields(alarm):
    assert "alarmId" in alarm, "Missing alarmId"
    assert "alarmName" in alarm, "Missing alarmName"
    assert "criticalityType" in alarm, "Missing criticalityType"
    assert "statusName" in alarm, "Missing statusName"
    assert alarm["statusName"] == "Active", f"Alarm {alarm['alarmId']} is not Active"
    
@pytest.mark.parametrize('alarm', read_csv_data('alarms_export.csv'))
def test_alarm_fields(alarm):
    assert alarm[7] =="a','larmId should not be empty"
    # assert alarm[21] == "ABM Skid", "Unexpected componentName"
      
      
  
if __name__ == '__main__':
    api = Test_api()
    api.test_api_requests()   