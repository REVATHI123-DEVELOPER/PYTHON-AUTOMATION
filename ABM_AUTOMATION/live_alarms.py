import requests
import logging
import http.client as http_client
import os
import csv
import time
import json
import uuid, json
from config_loader import load_config
from prometheus_client import Gauge, start_http_server

import logging
from opencensus.ext.azure.log_exporter import AzureLogHandler

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Replace with your Instrumentation Key or Connection String from Azure
logger.addHandler(AzureLogHandler(
    connection_string='InstrumentationKey=<YOUR-INSTRUMENTATION-KEY>'
))

# Example log entries
logger.info("Active alarms: 6")
logger.warning("Alarm threshold exceeded")
logger.error("Sensor disconnected")



# active_alarms_gauge = Gauge("active_alarms", "Current number of active alarms")
# start_http_server(8010)


# def log_active_alarms(alarms):
#     active = [a for a in alarms if a.get('statusName') == 'Active']
#     active_alarms_gauge.set(len(active)) # update metric
#     logging.info(f"Active alarms count: {len(active)}")
    

config=load_config('sit')
print(config)

Required_keys = {
"applicationsFilter", "plantsFilter", "componentsFilter", "statusFilter", "progressFilter", "criticalityFilter", "fromDate", "toDate", "uiView"  
}



# logging setup
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(name)s - %(message)s")

# res = requests.get('https://login.microsoftonline.com/5dab6fa3-3a5c-42e8-92b8-32983743dc0d/oauth2/v2.0/token?client-request-id=019b8c92-894e-7e9a-91fc-9faed93b122f')
# print(res.status_code)
# print(res.content)

API_URL = os.getenv('API_URL', 'https://default-url/')
ENDPOINT = os.getenv('ENDPOINT', '/api/v1/alarm/createAllAlarmsViewByCriteria' )
API_TOKEN = os.getenv('API_TOKEN')

# def log_active_alarms(alarms):
#     active = [a for a in alarms if a.get('statusName') == 'Active']
#     active_alarms_gauge.set(len(active))


# helper functionf for config
REQUIRED_KEYS = { "applicationsFilter", "plantsFilter", "componentsFilter", "statusFilter", "progressFilter", "criticalityFilter", "fromDate", "toDate", "uiView" }

def log_event(event_type, details, correlation_id=None):
    if correlation_id is None:
        correlation_id  = str(uuid.uuid4())
    logging.info(json.dumps({
"event": event_type, "details": details, "correlation_id": correlation_id       
    }
        
    ))
def load_config():
    env = os.getenv("APP_ENV", "sit").lower()
    config_path = os.path.join("config", f"config.{env}.json")
    logging.info(f'Loading config: {config_path}')
    
    try:
        with open(config_path, "r") as f:
            config = json.load(f)
    except FileNotFoundError:
        logging.error(f"Config file not found: {config_path}")
        raise
    except json.JSONDecodeError as e:
        logging.error(f"Invalid JSON in {config_path}: {e}")
        
    missing = REQUIRED_KEYS - set(config.keys())
    if missing:
        raise ValueError(f"Invalid config: missing keys {sorted(missing)}")
    return config

def build_payload(config:dict) -> dict:
    return {
     "statusFilter": config["statusFilter"], 
     "progressFilter": config["progressFilter"], 
     "criticalityFilter": config["criticalityFilter"],
     "applicationsFilter": config["applicationsFilter"],
     "accountsFilter": [], 
     "plantsFilter": config["plantsFilter"],
     "componentsFilter": config["componentsFilter"], 
     "fromDate": config["fromDate"],
     "toDate": config["toDate"], 
     "uiView": config["uiView"]   
    }
    
# LOGGING MECHANISM
# used to track events 
# levels of logging -> debug, info, warning, error nad critical
# -> logger.info, warning, error nad critical
headers = {
        'Authorization': f'Bearer {API_TOKEN}',
        'Content-Type': 'application/json'
      
    }
    
payload = {
"statusFilter":[],"progressFilter":[],"criticalityFilter":[],"applicationsFilter":[8],"accountsFilter":[],"plantsFilter":[169],"componentsFilter":[275092],"fromDate":"","toDate":"","uiView":None
    }
   
class AlarmClient:
    def __init__(self,api_url:str, endpoint: str,token:str):
        self.api_url = api_url
        self.endpoint =  endpoint
        self.token = token
        self.headers = {
            'Content-Type': 'application/json' 
        }
        if self.token:
            self.headers['Authorization'] = f'Bearer {self.token}'
            
    def get_live_alarms(self, payload:dict, timeout: int=30, retries: int = 3, backoff: int = 5):
        if not self.token:
            logging.error('API_TOKEN not set. Please export it in your environment.')
            return []
        
        url = self.api_url + self.endpoint
        logging.info(f'Requesting alarms from: {url}')
        
        for attempt in range(1, retries + 1):
            try:
                response = requests.post(url, headers=self.headers,json=payload, timeout = timeout)
                response.raise_for_status()
                data = response.json()
                
                if not isinstance(data.get('responseData'), list):
                    logging.error('"Unexpected response format."')
                    return []
                
                alarms = data.get('responseData',[]) or []
                logging.info(f"Retrieved {len(alarms)} alarms successfully on attempt {attempt}.")  
                return alarms
            
            except requests.exceptions.RequestException as e:
                logging.warning(f'API request failed: {e}')     
                if attempt < retries:
                    logging.info(f"Retrying in {backoff} seconds...")
                    time.sleep(backoff)
                    backoff *= 2
                else:
                    logging.error('All retry attempts failed')
                    return []
            except requests.exceptions.Timeout:
                logging.error("API request timed out")
            except ValueError:
                logging.error('Failed to parse JSON response')
                return []
# def get_live_alarms():
#     if not API_TOKEN:
#         logging.error('API_TOKEN not set. Please export it in your environment.')
#         return []
    
#     url = API_URL + ENDPOINT
#     logging.info(f'Requesting alarms from: {url}')
    
#     try:
#         response = requests.post(url, headers=headers, json = payload,timeout=30)
#         response.raise_for_status()
#         data = response.json()
#         alarms = data.get('responseData',[]) or []
#         logging.info(f"Retrieved {len(alarms)} alarms successfully.")
#         return alarms
#     except requests.exceptions.RequestException as e:
#         logging.error(f"API request failed: {e}")
#         return []
    
    def log_active_alarms(self,alarms):
        # start with any empty list
        active =[]
        for alarm in alarms:
            if alarm.get("statusName") == 'Active' and alarm.get('statusId') == 0:
                active.append(alarm)
        logging.info(f"Active alarms count: {len(active)}")
        
        
        # active_alarms_gauge.set(len(active))
        
        logging.info(f"Active alarms count: {len(active)}")
        
        for alarm in active:
            logging.info(
                        "AlarmId=%s AlarmName=%s Number=%s TypeId=%s App=%s",
                        alarm.get('alarmId'),
                        alarm.get('alarmName'),
                        alarm.get('alarmNumber'),
                        alarm.get('alarmTypeId'),
                        alarm.get('applicationName')
                        )
    def summarize_alarms(self, alarms:list):
        total = len(alarms)
        active = sum(1 for a in alarms if a.get('statusName') == 'Active')
        clear = sum(1 for a in alarms if a.get('statusName') == 'Clear')
        
        logging.info(f"Summary: Total={total}, Active={active}, Clear={clear}")
        return {"total": total, "active": active, "clear": clear}
    
    def save_to_csv(self, alarms: list,  filename: str = "alarms_snapshot.csv"):
        if not alarms:
            logging.info('No alarms to save')
            return
            
        keys =  sorted({k for a in alarms for k in a.keys()})
        
        try:
            
            with open(filename, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames = keys)
                writer.writeheader()
                writer.writerows(alarms)
        except Exception as e:
            logging.error(f"Failed to save CSV: {e}")

            
            
        logging.info(f"Saved {len(alarms)} alarms to {filename}")


      
                     
if __name__ == '__main__':
    try:
        client = AlarmClient(API_URL, ENDPOINT, API_TOKEN)
        config = load_config()
        payload = build_payload(config)

        logging.info("Metrics server running on port 8010. Waiting for Prometheus to scrape...")

        while True:
            alarms = client.get_live_alarms(payload)
            client.log_active_alarms(alarms)   # updates Prometheus gauge
            client.summarize_alarms(alarms)
            client.save_to_csv(alarms, filename="alarms_snapshot.csv")

            time.sleep(30)  # scrape/update every 30 seconds

    except Exception as e:
        logging.exception(f'Unhandled exception: {e}')

        # alarms = get_live_alarms()
        # log_active_alarms(alarms)
        
    # except Exception as e:
    #     print('Exception cause', str(e))
        
        
        