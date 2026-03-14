import pytest
from live_alarms import AlarmClient

@pytest.fixture
def sample_alarms():
    return [
        {"statusName": "Active", "statusId": 0, "alarmId": 1, "alarmName": "Test Alarm", "alarmNumber": "A001", "alarmTypeId": 10, "applicationName": "App1"},
        {"statusName": "Clear", "statusId": 1, "alarmId": 2, "alarmName": "Clear Alarm", "alarmNumber": "A002", "alarmTypeId": 20, "applicationName": "App2"}
    ]

def test_summarize_alarms(sample_alarms):
    client = AlarmClient("http://fake-url", "/endpoint", "fake-token")
    summary = client.summarize_alarms(sample_alarms)
    assert summary["total"] == 2
    assert summary["active"] == 1
    assert summary["clear"] == 1

import logging

def test_log_active_alarms(sample_alarms, caplog):
    caplog.set_level(logging.INFO)   # ensure INFO logs are captured
    client = AlarmClient("http://fake-url", "/endpoint", "fake-token")
    client.log_active_alarms(sample_alarms)
    assert "Active alarms count: 1" in caplog.text   # ✅ match the actual data
