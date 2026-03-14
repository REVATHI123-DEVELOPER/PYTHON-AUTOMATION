import json
import csv
import openpyxl

def read_json_data(filepath):
    with open(filepath,'r') as f:
        data_list =  json.load(f)
        
    # print(data_list)
    # return [(item,) for item in data_list]
    return data_list['responseData']
    
    
def read_csv_data(filepath):
    data_list=[]
    with open(filepath, 'r') as f:
        # I have to create an scv reader object such that it can read each row
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            # print(tuple(row))
            data_list.append(tuple(row))
    return data_list
        
# read_json_data(r'C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\ABM_AUTOMATION\pytest_alarms_testing\response.json')
read_csv_data(r'C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\ABM_AUTOMATION\pytest_alarms_testing\alarms_export.csv')


