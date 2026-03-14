import pytest
import requests_mock
from live_alarms import AlarmClient

def test_get_live_alarms_success():
    client = AlarmClient("http://fake-url", "/endpoint", "fake-token")
    
    fake_response = {
"responseData": [ {"statusName": "Active", "statusId": 0, "alarmId": 1, "alarmName": "Mock Alarm", "alarmNumber": "A123", "alarmTypeId": 10, "applicationName": "AppX"} ]       
    }
    
    
    with requests_mock.Mocker() as m:
        m.post("http://fake-url/endpoint", json=fake_response, status_code=200)
        alarms = client.get_live_alarms(payload={})
        
    assert len(alarms) == 1
    assert alarms[0]['alarmName'] == 'Mock Alarm'
        