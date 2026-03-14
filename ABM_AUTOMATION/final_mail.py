from datetime import datetime
from collections import defaultdict
import requests
from get_live_alarms import get_live_alarms
# from collections import defaultdict

API_URL = 'https://budig-bb-pltapi-01-i.azurewebsites.net'
END_POINT = '/api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId'
API_TOKEN = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY3ODcwMDM1LCJuYmYiOjE3Njc4NzAwMzUsImV4cCI6MTc2Nzk1NjczNSwiYWNyIjoiMSIsImFpbyI6IkFYUUFpLzhhQUFBQTNLcVljRjFrUGZodXQxNW9yTEJPdzQ2dWVub3BvTEw5dW1raGwxbVJnaTNFVWswdzZpeVV6em10UUxaQlZqNnlLOEY1OFhnRjliMm56aFgzRmVxby9uK0pSV3E3Qk9zOWNzQ2dWZlU1bmJhSTVkVncyYlBScWJ6VFNZQUFFdnNwYVA1MjRpcSsvYmpTMzJ1TDNwRk9hUT09IiwiYW1yIjpbInB3ZCIsInJzYSIsIm1mYSJdLCJhcHBpZCI6IjBkNWQ2ZDMzLTBhNzQtNDczYy05NzhlLWI0YmY4OTY3ZmM3YyIsImFwcGlkYWNyIjoiMCIsImRldmljZWlkIjoiMGM5ZWE0NGQtYmVkZi00M2Y2LWE1ZDctMjU2ZGU3ODBlZDVmIiwiZmFtaWx5X25hbWUiOiJCcnVuZ2kiLCJnaXZlbl9uYW1lIjoiUmV2YXRoaSIsImlwYWRkciI6IjE4MC4xNTEuNTcuMzQiLCJuYW1lIjoiUmV2YXRoaSBCcnVuZ2kiLCJvaWQiOiJhNTk2MGNjNi01NTk0LTQ5NmUtOWE5Ni1mYjVlNjRlNjVmYmEiLCJvbnByZW1fc2lkIjoiUy0xLTUtMjEtNzI1MzQ1NTQzLTIxMTE2ODc2NTUtNTE1OTY3ODk5LTExNzMyMSIsInJoIjoiMS5BVmNBbzItclhWdzY2RUtTdURLWU4wUGNEY0ZESlFVZTM1eERveFJUSWNyTWxNSGJBTWhYQUEuIiwic2NwIjoiQXBpX1Blcm1pc3Npb25zIENhbGVuZGFycy5SZWFkV3JpdGUgTWFpbGJveFNldHRpbmdzLlJlYWQgUGVvcGxlLlJlYWQuQWxsIFVzZXIuUmVhZCB1c2VyX2ltcGVyc29uYXRpb24iLCJzaWQiOiIwMDEyZjNhOS03NDE4LTVjMzQtNTk2NC1kNDdjN2E1ZTE0OTYiLCJzdWIiOiJUWkZNbXl2Wm9pNDhvMVRTd3hLb2xJLWNrXzk3N3lVTmZjei1GVjk5SW84IiwidGlkIjoiNWRhYjZmYTMtM2E1Yy00MmU4LTkyYjgtMzI5ODM3NDNkYzBkIiwidW5pcXVlX25hbWUiOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXBuIjoicmJydW5naUBidWNrbWFuLmNvbSIsInV0aSI6IktGQV9zODZ0UjBXVmcxV3V6Y2czQUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfZnRkIjoiYWxESVRicHZCb1dBeV83VUo5TndVSkgwWUpDQVM0eV9LNVZSQkhERTFZSUJkWE4zWlhOME15MWtjMjF6In0.hS9K9JweeI_R0oSBcGBn5vZ-wvVIFkzxUG4GOW6illNIDT8fGR9viM2p4pdvHzNj4VTVf0F4rP_jSiFd3alcYITM2cleNYJuIIIxuXoQBPnVhVVNrPY24Kbs34ssJarI7q990R__cqy3fI1DaQoBi_6O7qDGBbl5ux_p1pvkHJcZ1P0kUKAN1WhehGuuXeOrPuA1mVFkz1O0_1ClZgRHktw8pZ2rZhC_niAxNd-PVlyumVTQ7fPFH8Ul8zMmTCmp8x9wjIev_j4fTRczQA1hpsp16GQbBO86VfaNOdKSIh4Dc0Xa7mlSLbrUHWM8Sa56g653lxlHrTEa4JSo_OvZ4w'

STATIC_ABM_ALARM_LIST = alarms = [
    ("FS00001", "Flow meter LL"),
    ("FS00001", "Chemical Level LL"),
    ("FS00001", "Temp LL"),
    ("FS00001", "Stack Gas Temperature LL"),
    ("FS00001", "Conductivity LL"),
    ("FS00002", "Flow meter L"),
    ("FS00002", "Chemical Level L"),
    ("FS00002", "Temp L"),
    ("FS00002", "Stack Gas Temperature L"),
    ("FS00002", "Conductivity L"),
    ("FS00003", "Flow meter H"),
    ("FS00003", "Chemical Level H"),
    ("FS00003", "Temp H"),
    ("FS00003", "Stack Gas Temperature H"),
    ("FS00003", "Conductivity H"),
    ("FS00004", "Flow meter HH"),
    ("FS00004", "Chemical Level HH"),
    ("FS00004", "Temp HH"),
    ("FS00004", "Stack Gas Temperature HH"),
    ("FS00004", "Conductivity HH"),
    ("FS00005", "Chemical Level LL"),
    ("FS00005", "Flow meter LL"),
    ("FS00005", "Temp LL"),
    ("FS00005", "Stack Gas Temperature LL"),
    ("FS00005", "Conductivity LL"),
    ("FS00006", "Chemical Level L"),
    ("FS00006", "Flow meter L"),
    ("FS00006", "Temp L"),
    ("FS00006", "Stack Gas Temperature L"),
    ("FS00006", "Conductivity L"),
    ("FS00007", "Chemical Level H"),
    ("FS00007", "Flow meter H"),
    ("FS00007", "Temp H"),
    ("FS00007", "Stack Gas Temperature H"),
    ("FS00007", "Conductivity H"),
    ("FS00008", "Chemical Level HH"),
    ("FS00008", "Flow meter HH"),
    ("FS00008", "Temp HH"),
    ("FS00008", "Stack Gas Temperature HH"),
    ("FS00008", "Conductivity HH"),
    ("FS00009", "Temp LL"),
    ("FS00009", "Flow meter LL"),
    ("FS00009", "Chemical Level LL"),
    ("FS00009", "Stack Gas Temperature LL"),
    ("FS00009", "Conductivity LL"),
    ("FS00010", "Temp L"),
    ("FS00010", "Flow meter L"),
    ("FS00010", "Chemical Level L"),
    ("FS00010", "Stack Gas Temperature L"),
    ("FS00010", "Conductivity L"),
    ("FS00011", "Temp H"),
    ("FS00011", "Flow meter H"),
    ("FS00011", "Chemical Level H"),
    ("FS00011", "Stack Gas Temperature H"),
    ("FS00011", "Conductivity H"),
    ("FS00012", "Temp HH"),
    ("FS00012", "Flow meter HH"),
    ("FS00012", "Chemical Level HH"),
    ("FS00012", "Stack Gas Temperature HH"),
    ("FS00012", "Conductivity HH"),
    ("FS00013", "Stack Gas Temperature LL"),
    ("FS00013", "Flow meter LL"),
    ("FS00013", "Chemical Level LL"),
    ("FS00013", "Temp LL"),
    ("FS00013", "Conductivity LL"),
    ("FS00014", "Stack Gas Temperature L"),
    ("FS00014", "Flow meter L"),
    ("FS00014", "Chemical Level L"),
    ("FS00014", "Temp L"),
    ("FS00014", "Conductivity L"),
    ("FS00015", "Stack Gas Temperature H"),
    ("FS00015", "Flow meter H"),
    ("FS00015", "Chemical Level H"),
    ("FS00015", "Temp H"),
    ("FS00015", "Conductivity H"),
    ("FS00016", "Stack Gas Temperature HH"),
    ("FS00016", "Flow meter HH"),
    ("FS00016", "Chemical Level HH"),
    ("FS00016", "Temp HH"),
    ("FS00016", "Conductivity HH"),
    ("FS00017", "Boiler Water Conductivity value below Low Low limit"),
    ("FS00018", "Boiler Water Conductivity value below Low limit"),
    ("FS00019", "Boiler Water Conductivity value above High limit:Potential for scaling issues"),
    ("FS00020", "Boiler Water Conductivity value above High High limit:High potential for scaling issues"),
    ("FS00021", "Temperature value below Low Low limit: Check boiler operation"),
    ("FS00022", "Temperature value below Low limit: Check boiler operation"),
    ("FS00023", "Temperature value above High limit: Check boiler operation"),
    ("FS00024", "Temperature value below High High limit: Check boiler operation"),
    ("FS00025", "Softener conductivity value below Low Low limit: Check softener regeneration"),
    ("FS00026", "Softener conductivity value below Low limit: Check softener regeneration"),
    ("FS00027", "Softener conductivity value above High limit"),
    ("FS00028", "Softener conductivity value above High High limit"),
    ("FS00029", "Feed Water Temperature value below Low Low limit"),
    ("FS00030", "Feed Water Temperature value below Low limit"),
    ("FS00031", "Feed Temperature value above High limit"),
    ("FS00032", "Feed Temperaute value above High High limit"),
    ("FS00033", "Relay 1 Pump Timeout: Check pump/valve/inventory"),
    ("FS00034", "Relay 2 Pump Timeout: Check pump/valve/inventory"),
    ("FS00035", "Relay 3 Pump Timeout: Check pump/valve/inventory"),
    ("FS00036", "Relay 4 Pump Timeout: Check pump/valve/inventory"),
    ("FS00037", "Relay 5 Pump Timeout: Check pump/valve/inventory"),
    ("FS00038", "Relay 6 Pump Timeout: Check pump/valve/inventory"),
    ("FS00039", "Relay 7 Pump Timeout: Check pump/valve/inventory"),
    ("FS00040", "Relay 8 Pump Timeout: Check pump/valve/inventory"),
    ("FS00041", "Steel Corrosion rate above High limit"),
    ("FS00042", "Steel Corrosion rate above High High limit"),
    ("FS00043", "Copper Corrosion rate above High limit"),
    ("FS00044", "Copper Corrosion rate above High High limit"),
    ("FS00045", "E-Stop active"),
    ("FS00046", "System Interlock Activated: Pumps are off"),
    ("FS00047", "No Flow"),
    ("FS00049", "No Data Alarm – System not communicating with Ackumen beyond configured time limit"),
    ("FS00050", "Sensor Board Comm Error"),
    ("FS00051", "Relay Board Comm Error"),
    ("FS00066", "pH value above High High limit"),
    ("FS00067", "pH value above High limit"),
    ("FS00068", "pH value below Low limit"),
    ("FS00069", "pH value below Low Low limit"),
    ("FS00100", "Digital Counter 1 value above High limit"),
    ("FS00101", "Digital Counter 1 value above HH limit"),
    ("FS00102", "Digital Counter 2 value above High limit"),
    ("FS00103", "Digital Counter 2 value above HH limit"),
    ("OX00001", "Temperature out of range"),
    ("OX00003", "FC High high"),
    ("OX00004", "FC High"),
    ("OX00005", "FC Low"),
    ("OX00006", "FC Low Low"),
    ("OX00007", "Air in sensor"),
    ("OX00009", "Motor RPM Low"),
    ("OX00010", "Motor Stalled"),
    ("UD00863", "Gencric Test"),
]




# if i want to access ro first fieve lemenets in an list 
# print(STATIC_ABM_ALARM_LIST[:5])

# for alarm_id in STATIC_ABM_ALARM_LIST:
#     print(alarm_id)
    
# print(STATIC_ABM_ALARM_LIST[1:])
# print(STATIC_ABM_ALARM_LIST[2:])
# print(STATIC_ABM_ALARM_LIST[1:5])
# print(STATIC_ABM_ALARM_LIST[3:6])
# print(STATIC_ABM_ALARM_LIST[5:8])
# print(STATIC_ABM_ALARM_LIST[5:9])
# print(STATIC_ABM_ALARM_LIST[:10])

# grouped = defaultdict(STATIC_ABM_ALARM_LIST)
# print(grouped)


# for alarm_id in STATIC_ABM_ALARM_LIST:
#     print(alarm_id)
    
    
# exists = False
# for alarm in STATIC_ABM_ALARM_LIST:
#     alarm_id = alarm[0]
#     if alarm_id == 'FS00068':
#         exists = True
#         break
    
# print('exists', exists)


# if i want to group the alarm descrptions inside the alarm id then i will do this
# grouped_alarms = defaultdict(list)

# for alarmid, description in STATIC_ABM_ALARM_LIST:
#     grouped_alarms[alarmid].append(description) 
    
# for alarm_instance in grouped_alarms['FS00001']:
#     print(alarm_instance)


# group_items = defaultdict(list)

# for alarm_id , description in STATIC_ABM_ALARM_LIST:
#     group_items[alarm_id].append(description)
    
# for alarm_id, description in group_items.items():
#     print(f"{alarm_id}: {len(description)} descriptions")
  

# orp = []
# for alrm_id, description in STATIC_ABM_ALARM_LIST:
#     if 'ORP' in description:
#         orp.append(alrm_id)
        
# print(orp)
        

# ph = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if 'pH' in description:
#         ph.append(alarm_id)
        
# print(ph)

# ic an alos store this data in set as well
# time_out_alarms = set()

# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if 'Copper' in description:
#         time_out_alarms.add(alarm_id)
        
# print(time_out_alarms)

# conductivity_storing = []

# for alarm_id,  description in STATIC_ABM_ALARM_LIST:
#     print(alarm_id)
#     print(description)
#     if 'Conductivity' in STATIC_ABM_ALARM_LIST:
#         conductivity_storing.add(description)
        
# for sort in sorted(conductivity_storing):
#     print(sort)


# ph = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if 'Relay' in description:
#         ph.append(description)
        
# print(ph)


# from collections import defaultdict


# severity_groups = defaultdict(list)
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if description.endswith('LL'):
#         severity_groups['LL'].append(alarm_id)
    
#     if description.endswith('L'):
#         severity_groups['L'].append(alarm_id)
    
#     if description.endswith('HH'):
#         severity_groups['HH'].append(alarm_id)
        
#     if description.endswith('H'):
#         severity_groups['H'].append(alarm_id)
        
# for level in ['LL', 'L', 'HH', 'H']:
#     print(sorted(set))
        
        
# from collections import defaultdict

# severity_groups=defaultdict(list)

# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if description.endswith('HH'):
#         severity_groups['HH'].append(alarm_id)
#     if description.endswith('LL'):
#         severity_groups['LL'].append(alarm_id)
#     if description.endswith['L']:
#         severity_groups['L'].append(alarm_id)
#     if description.endswith['H']:
#         severity_groups['H'].append(alarm_id)
    
# for level  in ['HH','LL','L','H']:
#     print(f"{level}: {sorted(set(severity_groups[level]))}")
    
# seen = set()
# duplicates = set()

# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if alarm_id in seen:
#         duplicates.add(alarm_id)
#     else:
#         seen.add(alarm_id)
    
    
#     if duplicates:
#         print(sorted(duplicates))
#     else:
#         print('all alarms ids are unique')

# alarm_lookup = {}

# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     alarm_lookup[alarm_id] =  description
    
# # sample telemetry input
# telemetry = {'alarmID':'FS00033'}

# alarm_id = telemetry.get('alarmId')

# if alarm_id in alarm_lookup:
#     telemetry['description']  =  alarm_lookup[alarm_id]
# else:
#     telemetry['description'] = 'Unknown alarm id'
    
# print(telemetry)
# import json
# with open(r'C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\ABM_AUTOMATION\alarms.json', 'r') as f:
#     STATIC_ABM_ALARM_LIST = json.load(f)
    
    
# print(STATIC_ABM_ALARM_LIST)
# keywords = 'Ph'
# store_des = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if keywords in description:
#         store_des.append(alarm_id)
# print(sorted(set(alarm_id)))
    

    
# from collections import defaultdict

# alarm_map = defaultdict(set)

# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     alarm_map[alarm_id].add(description)
    
# print(alarm_map)


# conflicts = {}
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if len(description) > 1:
#         conflicts[alarm_id] = description
        
# print(conflicts)

# for alarm_id, description in conflicts.items():
#     print(f"{alarm_id} has conflicting descriptions: {description}")
    
#practice alarms_list again and again
# there will be an list and then tuples
# print(STATIC_ABM_ALARM_LIST[1:6]) 
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     print(f"alarm_id:{alarm_id}, description:{description}")

# keyword = 'Conductivity'
# append_elements = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if keyword in description:
#         append_elements.append(alarm_id)
        
# print(append_elements)


# group descriptions by alarm_id


# print(STATIC_ABM_ALARM_LIST[1:])
# print(STATIC_ABM_ALARM_LIST[2:5])
# print(STATIC_ABM_ALARM_LIST[2:9])

# keyword = 'pH value'
# lst= []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if keyword in description:
#         lst.append(alarm_id)
        
# print(lst)
        
# keyword = 'ORP'
# append_elements = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if keyword in description:
#         append_elements.append(alarm_id)
        
# print(append_elements)



# keyword = 'Motor RPM Low'
# listing = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if keyword in description:
#         listing.append(alarm_id)
        
        
# print(listing)


# print(STATIC_ABM_ALARM_LIST[1:8])
# print(STATIC_ABM_ALARM_LIST[5:9])
# print(STATIC_ABM_ALARM_LIST[2:10])

# keyword=  'pH value'
# list1 = []
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if keyword in description:
#         list1.append(alarm_id)
        
        
# group_items = defaultdict(list)

# for alarm_id , description in STATIC_ABM_ALARM_LIST:
#     group_items[alarm_id].append(description)
    
# for alarm_id, description in group_items.items():
#     print(f"{alarm_id}: {len(description)} descriptions")

# grouping_items = defaultdict(list)
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     grouping_items['alarmid'].append(description)
    
# for alarm_id, description in grouping_items.items():
#     print(f"{alarm_id}: {len(description)} descriptions")
    
    
# from collections import defaultdict

# dictionary = defaultdict(list)
# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if description.endswith('HH'):
#         dictionary['HH'].append(alarm_id)
#     if description.endswith('LL'):
#         dictionary['LL'].append(alarm_id)
#     if description.endswith('L'):
#         dictionary['L'].append(alarm_id)
#     if description.endswith('H'):
#         dictionary['H'].append('H')
        
# print(dictionary)


# from collections import defaultdict

# alarm_map = defaultdict(set)
# # set is unorderable, unchaenagable and then it wont allow the duplicate values


# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     alarm_map[alarm_id].add(description)

# for alarm_id, description in alarm_map.items():
#     if len(description) > 1:
#         print(f"{alarm_id} has conflicting descriptions: {description}")
        
        
# using set using a seen to catch duplciates 

# duplicates
# ->one is set
# 2-> dictionary

# seen =  set()

# duplciates = set()
# for entry in STATIC_ABM_ALARM_LIST:
#     if entry in seen:
#         duplciates.add(entry)
#     else:
#         seen.add(entry)
        
# print(duplciates)
    
    
# conflicts = {}


# for alarm_id, description in STATIC_ABM_ALARM_LIST:
#     if alarm_id in conflicts and conflicts[alarm_id]!= description:
#         print(f"Conflict: {alarm_id} has multiple descriptions: '{conflicts[alarm_id]}' and '{description}'")
#     else:
#         conflicts[alarm_id] = description


url =  'https://budig-bb-pltapi-01-i.azurewebsites.net'
endpoint = 'api/v1/alarmconfiguration/getAllAlarmConfigurationByDeviceId'
Api_token = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSIsImtpZCI6IlBjWDk4R1g0MjBUMVg2c0JEa3poUW1xZ3dNVSJ9.eyJhdWQiOiJhcGk6Ly8wNTI1NDNjMS1kZjFlLTQzOWMtYTMxNC01MzIxY2FjYzk0YzEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC81ZGFiNmZhMy0zYTVjLTQyZTgtOTJiOC0zMjk4Mzc0M2RjMGQvIiwiaWF0IjoxNzY3OTU4NjcxLCJuYmYiOjE3Njc5NTg2NzEsImV4cCI6MTc2ODA0NTM3MSwiYWNyIjoiMSIsImFpbyI6IkFYUUFpLzhhQUFBQWIrKzYySzQxUW5lam14a3h0cjFoaGVkaDVvTXpPczhhQzVOL2lXcmhKRGJ6TDRweSsrY1FTTkFpUEgxMUlWTjY0THh4QWk2aEphbE83ZkpOaGoyVE14K0IxRXNQVFVKditUZVdrNDgwZWo0Uk1nZkc0L2VzWGRiUWZMYWJPa0o1UnNySTRHbmVOU1lqUlVkRE40ZGJJdz09IiwiYW1yIjpbInB3ZCIsInJzYSIsIm1mYSJdLCJhcHBpZCI6IjBkNWQ2ZDMzLTBhNzQtNDczYy05NzhlLWI0YmY4OTY3ZmM3YyIsImFwcGlkYWNyIjoiMCIsImRldmljZWlkIjoiMGM5ZWE0NGQtYmVkZi00M2Y2LWE1ZDctMjU2ZGU3ODBlZDVmIiwiZmFtaWx5X25hbWUiOiJCcnVuZ2kiLCJnaXZlbl9uYW1lIjoiUmV2YXRoaSIsImlwYWRkciI6IjE4Mi43OC4xMC4xMTQiLCJuYW1lIjoiUmV2YXRoaSBCcnVuZ2kiLCJvaWQiOiJhNTk2MGNjNi01NTk0LTQ5NmUtOWE5Ni1mYjVlNjRlNjVmYmEiLCJvbnByZW1fc2lkIjoiUy0xLTUtMjEtNzI1MzQ1NTQzLTIxMTE2ODc2NTUtNTE1OTY3ODk5LTExNzMyMSIsInJoIjoiMS5BVmNBbzItclhWdzY2RUtTdURLWU4wUGNEY0ZESlFVZTM1eERveFJUSWNyTWxNSGJBTWhYQUEuIiwic2NwIjoiQXBpX1Blcm1pc3Npb25zIENhbGVuZGFycy5SZWFkV3JpdGUgTWFpbGJveFNldHRpbmdzLlJlYWQgUGVvcGxlLlJlYWQuQWxsIFVzZXIuUmVhZCB1c2VyX2ltcGVyc29uYXRpb24iLCJzaWQiOiIwMDEyZjNhOS03NDE4LTVjMzQtNTk2NC1kNDdjN2E1ZTE0OTYiLCJzdWIiOiJUWkZNbXl2Wm9pNDhvMVRTd3hLb2xJLWNrXzk3N3lVTmZjei1GVjk5SW84IiwidGlkIjoiNWRhYjZmYTMtM2E1Yy00MmU4LTkyYjgtMzI5ODM3NDNkYzBkIiwidW5pcXVlX25hbWUiOiJyYnJ1bmdpQGJ1Y2ttYW4uY29tIiwidXBuIjoicmJydW5naUBidWNrbWFuLmNvbSIsInV0aSI6ImwtMGJoZzRxMEVhNUptWUlvd2FtQUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfZnRkIjoiRlhhRXVWY0Jsc0hrdXJJSEtRQmlYRGlhTHNETktZSGZsRzNpZGY1NlVGZ0JkWE51YjNKMGFDMWtjMjF6In0.WxqR6OeRDgSW9yIl9hwiFNLcfPjCDfVw_717nMhG_VT6N13ORK79OvTr2UcYL_3Q2ZX-F1hytHVmKQqOx1hDNrvrCfgYXlyzvlL13yK03dVR2YKSOlfefhtWWRiVgf4NbArLJqRWVGuq_5Kvyt1mfZJdPZZQHlu6nyQ_sWv-n0tqZoYxQe0wCorCgewo0l0sjrXMrQfvZB2mSOtsdRHz_m8I5-8FGPePbyBSYjPYaV2BKv8qDQQhHrKs7JaV5wvlxONqEOldioNxqLn4KpcKdjUpKM_A0gU1SOVqOgj3CrjEI2qTdTcKna3RNtgPFUz7rXUE-3ttvWaoPZWdn5JzBg'

complete_url = url + endpoint
print(complete_url)
          
          
headers = {
    "Authorization": f"Bearer {Api_token}", 
    "Content-Type": "application/json"  
}
print(headers)  

payload = {
        "deviceId": 4263,
        "pagination": {"page": 1, "pageSize": 500}
    
}  


response = requests.post(url, headers= headers, json=payload)
print(response.status_code) 
print(response.headers.get('Content-Type'))
print(response.text)



# def get_live_alarms():
#     ui_alarms = [
# {"alarmId": 1001, "statusName": "Active"}, {"alarmId": 1002, "statusName": "Clear"}, {"alarmId": 1001, "statusName": "Active"},
#     ]
    
    
#     occurance_count = {}
    
#     for alarm in ui_alarms:
#         alarm_id=alarm.get('alarmId')
#         if alarm_id in occurance_count:
#             occurance_count[alarm_id] += 1
#         else:
#             occurance_count[alarm_id] = 1
            
            
#     return ui_alarms, occurance_count


# ui_alarms, occurance_count =get_live_alarms
# print(ui_alarms)
# print(occurance_count)


# def get_live_alarms():
#     ui_alarms = [
# {"alarmId": 1001, "statusName": "Active"}, {"alarmId": 1002, "statusName": "Clear"}, {"alarmId": 1001, "statusName": "Active"},
#     ]
    
#     occurance_count = {}
    
#     for alarm in ui_alarms:
#         alarm_id=alarm.get('alarmId')
#         if alarm_id in occurance_count:
#             occurance_count[alarm_id] += 1
#         else:
#             occurance_count[alarm_id] = 1
#     return ui_alarms,occurance_count

# ui_alarms, occurance_count=get_live_alarms()
# print(ui_alarms)
# print(occurance_count)


# products = [
#     ("PRD0001", "Wireless Bluetooth Headphones"),
#     ("PRD0002", "Mechanical Gaming Keyboard"),
#     ("PRD0003", "Ergonomic Office Chair"),
#     ("PRD0004", "27-inch 4K Monitor"),
#     ("PRD0005", "Portable External SSD 1TB"),
#     ("PRD0006", "Smartphone Stand with Adjustable Angle"),
#     ("PRD0007", "Noise Cancelling Microphone"),
#     ("PRD0008", "USB-C Docking Station"),
#     ("PRD0009", "Fitness Smartwatch"),
#     ("PRD0010", "Reusable Water Bottle – Stainless Steel"),
# ]

# empty_dict = {}
# for product_id, description in products:
#     if product_id in empty_dict:
#         empty_dict[product_id].append(description)
#     else:
#         empty_dict[product_id] =  [description]
        
# print(empty_dict)   


# from collections import defaultdict


# ui_alarms = [ 
#  {"alarmId": 1001, "statusName": "Active"}, {"alarmId": 1002, "statusName": "Clear"}, {"alarmId": 1001, "statusName": "Active"},
#  ]
# grouped=defaultdict(list)

# for ui_alarm in ui_alarms:
#     grouped[ui_alarm['statusName']].append(ui_alarm['alarmId'])
    
# print(grouped)


# alarm_lookup = {
#     1001:'Overheating detected',
#     1002:'System clear'
# }

# ui_alarms = [
#     {"alarmId": 1001, "statusName": "Active"},
#     {"alarmId": 1002, "statusName": "Clear"},
#     {"alarmId": 1003, "statusName": "Active"}  # unknown ID to validate
# ]

# unknown_label = 'Unknown'
# enriched = []
# for ui_alarm in ui_alarms:
#     alarm_id = ui_alarm.get('alarmId')
#     status_name = ui_alarm.get('statusName')
#     description = alarm_lookup.get(alarm_id, unknown_label)
    
#     enriched.append(
#         {
#             "alarm_id":alarm_id,
#             "status_name":status_name,
#             'description':description
#         }
#     )
    
# print(enriched)

# ui_alarms =[
    
#         {"alarmId": 1001, "statusName": "Active"}, {"alarmId": 1002, "statusName": "Clear"}, {"alarmId": 1001, "statusName": "Active"},
    
# ]

# occurance_count = {}
# for ui_alarm in ui_alarms:
#     alarm_id=ui_alarm.get('alarmId')
#     if alarm_id in occurance_count:
#         occurance_count[alarm_id] += 1
#     else:
#         occurance_count[alarm_id] = 1
        
# print(occurance_count)


ui_alarms =[
    
        {"alarmId": 1001, "statusName": "Active"}, {"alarmId": 1002, "statusName": "Clear"}, {"alarmId": 1001, "statusName": "Clear"},
    
]

from collections import defaultdict

state_group=defaultdict(list)

for ui_alarm in ui_alarms:
    state_group[ui_alarm['alarmId']].append(ui_alarm['statusName'])
print(state_group)
    




    