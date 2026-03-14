import requests
import logging
import http.client as http_client

API_URL = 'https://bigbangapi-staging-app.azurewebsites.net'
ENDPOINT = '/api/v1/system/getSystemAssociations'
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY0NjU5MTA4LCJuYmYiOjE3NjQ2NTkxMDgsImV4cCI6MTc2NDc0NTgwOCwiYWNyIjoiMSIsImFpbyI6IkFVUUF1LzhhQUFBQUg1UzVYQmVCOVI1blI4VkF1c0l4bXpiYXB6RmxIZzI3TlZJajJhelNGWU8zbkdORVNTMWxqMWc2bS96ZjBDZGVIdld2QUNZK21yK0tlNXdGbHRmK3ZRPT0iLCJhbXIiOlsicHdkIiwicnNhIl0sImFwcGlkIjoiMGQ1ZDZkMzMtMGE3NC00NzNjLTk3OGUtYjRiZjg5NjdmYzdjIiwiYXBwaWRhY3IiOiIwIiwiZGV2aWNlaWQiOiIwYzllYTQ0ZC1iZWRmLTQzZjYtYTVkNy0yNTZkZTc4MGVkNWYiLCJmYW1pbHlfbmFtZSI6IkJydW5naSIsImdpdmVuX25hbWUiOiJSZXZhdGhpIiwiaXBhZGRyIjoiMTgyLjc4LjEwLjExNCIsIm5hbWUiOiJSZXZhdGhpIEJydW5naSIsIm9pZCI6ImE1OTYwY2M2LTU1OTQtNDk2ZS05YTk2LWZiNWU2NGU2NWZiYSIsIm9ucHJlbV9zaWQiOiJTLTEtNS0yMS03MjUzNDU1NDMtMjExMTY4NzY1NS01MTU5Njc4OTktMTE3MzIxIiwicmgiOiIxLkFWY0FvMi1yWFZ3NjZFS1N1REtZTjBQY0RjRkRKUVVlMzV4RG94UlRJY3JNbE1IYkFNaFhBQS4iLCJzY3AiOiJBcGlfUGVybWlzc2lvbnMgQ2FsZW5kYXJzLlJlYWRXcml0ZSBNYWlsYm94U2V0dGluZ3MuUmVhZCBQZW9wbGUuUmVhZC5BbGwgVXNlci5SZWFkIHVzZXJfaW1wZXJzb25hdGlvbiIsInNpZCI6IjAwMTJmM2E5LTc0MTgtNWMzNC01OTY0LWQ0N2M3YTVlMTQ5NiIsInN1YiI6IlRaRk1teXZab2k0OG8xVFN3eEtvbEktY2tfOTc3eVVOZmN6LUZWOTlJbzgiLCJ0aWQiOiI1ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQiLCJ1bmlxdWVfbmFtZSI6InJicnVuZ2lAYnVja21hbi5jb20iLCJ1cG4iOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXRpIjoiZVNEckgxZk5kMENwdUNxUkN3c1ZBUSIsInZlciI6IjEuMCIsInhtc19mdGQiOiJxMXlnZ3lrLTRLTm93MlY2QmJoU19Jemk2SzJzdVloTDFuVnJua1hOVnV3QmRYTjNaWE4wTXkxa2MyMXoifQ.CRFaG71PqO4enK1YOKAfLsGnmoGf-gaIoMhRC3ByoaSnsZ3LPnqMIy5mTiXH-JQZeaiQOrTVMb9p8rjVwwGPHR1mTC_28EdP_jyahrfF46lQk5d_pxzZ8-UhGH75wKsbhzTgGJ4ltp2JQLirMTlkTDpB193_Bhc4sOfA_JtdJPqB6ab3Rg-qylZMSP5BeJGR-M5mbItz98rk0Way25XNS1cX2ZWcjlMg6pYwv2DUTY4PaxHy_1QXapmIukY7VPvDwdzxbrC3jsIqG2H9GtIyjejGB8PQ6WO0pbdphtj8OX3MCbVjQ_S0lsWDSw77NIq50jHuCJ56KaVf-hjT_nCfHA'
http_client.HTTPConnection.debuglevel =  1
logging.basicConfig(level=logging.DEBUG)

def get_device_details(application_id,target_id):
    url =  API_URL + ENDPOINT
    headers = {
        'Authorization': f"Bearer {API_TOKEN}",
        'Content-Type': 'application/json'
    }
    
    payload =  {
        'applicationID': application_id
    }
    
    try:
        response =  requests.post(url,headers=headers,json=payload)
        logging.debug(f"request url: {url}")
        logging.debug(f"response status: {response.status_code}")
        
        if response.status_code == 200:
            print("success")
            print("status code", response.status_code)
            
            data = response.json()
            
            print("---search for device-----")
            found = False
            for system in data.get('systemAssociations'):
                if system['id'] == target_id:
                    found =  True
                    print("---- Selected Device ----")
                    print("ID:", system["id"])
                    print("Plant Name:", system["plantName"])
                    print("System Name:", system["systemName"])
                    print("Application Name:", system["applicationName"])
                    print("Skid Name:", system["skidName"])
                    print("Edge Device ID:", system["edgeDeviceId"])
                    print("Criticality:", system["criticalityType"])
                    print("Device Mode:", system["deviceMode"])
                    print("Components:", system.get("components"))
                    print("--------------------------")
                    break
            if not found:
                print(f"no device found with id {target_id}")
            return data
        else:
            print("error message")
            print(response.text)
            
        print("----request metadata-----")
        print('request headers', response.request.headers)
        print('request body', response.request.body)
        
        response.raise_for_status()
        
    except requests.exceptions.HTTPError as http_err:
        print("Http error occured:", http_err)
    except requests.exceptions.RequestException as req_err:
        print("Request error occured:", req_err)
        
        
        
if __name__ == "__main__":
    try:
        # Example: ACM applicationId = 1, and target system ID = 5437
        get_device_details(application_id=1, target_id=4970)
    except Exception as e:
        print("Unhandled error:", str(e))    
        
        
        
        
# If there are duplicate id present in the alarms page i can definely find the duplciate swill be alarm ids