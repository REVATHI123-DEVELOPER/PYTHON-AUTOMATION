from datetime import datetime
import time
import paramiko
from collections import defaultdict
from datetime import datetime
from collections import defaultdict



# credentials = [
#     {
#         'ipaddress':'10.12.1.2',
#         'port':22,
#         'username':'revathi',
#         'password':'Revathi006@'
        
#     },
#     {
#         'ipaddress':'11.12.3.4',
#         'port':24,
#         'username':'subha',
#         'password':'Suma@345'
#     }, 
#     {
#         'ipaddress':'45.1.2.3',
#         'port':25,
#         'username':'swetha',
#         'password': 'swetha'
#     },
#     {
#         'ipaddress':'45.1.2.3',
#         'port':25,
#         'username':'swetha',
#         'password': 'swetha@3456'
#     }
# ]

# for cred in credentials:
#     if cred['port'] > 22:
#         print(f'filtered->{cred['ipaddress']} uses port{cred['port']}')

# port = []
# for cred in credentials:
#     port.append(cred['port'])

# print(port)
# store_username = []
# for cred in credentials:
#     store_username.append(cred['username'])
    
# print(store_username)

# store all password
# store_password = []
# for cred in credentials:
#     store_password.append(cred['username'])
    
# print(store_password)

# ip_lookup = {}
# for cred in credentials:
#     ip_lookup[cred['ipaddress']] =  cred
    
# print(ip_lookup)
# print(ip_lookup['10.12.1.2']['username'])


    # 

# sorting the ipaddress
# sorted_credentials = sorted(credentials, key =  lambda cred:cred['port'])
# for cred in sorted_credentials:
#     print(f"{cred['ipaddress']} -> port{cred['port']}")
    
  
# mapping the username with the ipaddress
# user_map = {}
# for cred in credentials:
#     user = cred['username']
#     ip_address = cred['password']
    
#     if user in user_map:
#         user_map[user].append(ip_address)
#     else:
#         user_map[user] = [ip_address]
        
# thi is loopig through the duplicate elementsinan list and then there will be an dictioanry
# my_list = [1,2,3,4,5,6,7,7,6,4,3]
# dict = {}
# for item in my_list:
#     if item in dict:
#         dict[item] += 1
#     else:
#         dict[item] = 1


# if ther enay duplciaes in the file we will do this
# list_append = []
# ip_duplicates_count = {}
# for cred in credentials:
#    ip =  cred['ipaddress']
#    if ip in ip_duplicates_count:
#        ip_duplicates_count[ip] += 1
#    else:
#        ip_duplicates_count[ip] = 1

# for ip, count in ip_duplicates_count.items():
#     if count > 1:
#         list_append.append(ip_address)
        
# print(ip_duplicates_count)
        
        
# while logging into website or else anytig
# sppoe lets say the there is an requirend fileds will be there-> username, password, port and password okay
# if any of this fileds are miing then i can go to some other things

# required_fields = ['username', 'ipaddress', 'port', 'renuka']
        
# for cred in credentials:
#     missing = []
#     for item in required_fields:
#         if item not in cred:
#             missing.append(item)
#     if missing:
#         print('missing', missing)

# print('missing', missing)


# for cred in credentials:
#     username = cred['username']
#     password = cred['password']
#     port = cred['port']
#     ip_address = cred['ipaddress']
    
#     print(f"login as user: {username}, passowrd:{password}, port: {port}, ip_address: {ip_address}")
    
#     if password:
#         print("login siccessful")
#     else:
#         print('login failed')
    
    
# to detect the week 

# weak_passwords = ['admin','1234','password','root','guest']

# for cred in credentials:
#     user=cred['username']
#     password = cred['password']
    
#     if len(password) < 6 or password.lower() in weak_passwords or password == user:
#         print(f"week password detecte {user}:{password}")  

# targeting the passwords related to the target user
# target_user = 'subha'
# found =  False

# for cred in credentials:
#     if cred['username'] == target_user:
#         print('credential found')
#         found =  True
#     else:
#         print('not found')        
    
# valid_alarm_states = ['Active', 'Clear', 'OnMon', 'OffMon']


# def connect_to_controller(creds):
#     ssh =  paramiko.SSHClient()
#     ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
#     ssh.connect(
#         creds['ip']
#         port = creds['port']
#         username = creds['username']
#         password = creds['password']
        
#     )
    
#     print('connected to controller successfully')
#     return ssh
    
    
credentials = {
    'ipaddress':'10.84.99.134',
    'port':2223,
    'username':'root',
    'password':'Bul@bAckumenCM21'
}

print(credentials)
print(credentials['ipaddress'])
print(credentials['port'])
print(credentials['username'])
print(credentials['password'])


def connect_ssh_to_controller(creds):
    # establish the ssh connection to thecontroller
    
    ssh= paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    
    ssh.connect(
        hostname = creds['ipaddress'],
        port =  creds['port'],
        username= creds['username'],
        password = creds['password']
    )
    
    print('controller connection happened successfully')
    return ssh

ssh_connection_calling = connect_ssh_to_controller(credentials)
print(ssh_connection_calling)


# valid_alarm_states = ['Active', 'Clear', 'OnMon', 'OffMon']

# for state in valid_alarm_states:
#     print(state)


# # checking the condition
# if 'OnMon' in valid_alarm_states:
#     print('it is valid alarm state')
# else:
#     print('the alarm state is not present')
    
    
# # suppose in an list i wnat to ad the elemets
# valid_alarm_states.append('onnn')
# valid_alarm_states.insert(2,'pending')
    
# valid_alarm_states.remove('Active')
# valid_alarm_states.pop()
# print(valid_alarm_states)

# valid_alarm_states.sort()
# valid_alarm_states.clear()
# valid_alarm_states.reverse()

# copy_list =  valid_alarm_states.copy()
# print(copy_list)

# valid_alarm_states[1:3]
# print(valid_alarm_states)  
        
    
        
line = 'TAG123 ALARM001 Active'
raw = line.strip()
print(raw)

if not raw:
    print('step 2- line is empty, returning nonw')

parts = raw.split()
print(parts)

if len(parts)>3:
    print('step 4 not enough parts')
    
    
telemetry_tag=parts[0]
alarm_id = parts[1]
state =  parts[2]
print(telemetry_tag)
print(alarm_id)
print(state)


valid_alarm_states = ['Active', 'Clear', 'OnMon', 'OffMon']


if state not in valid_alarm_states:
    print('invalid state')
    # return None

result = {
    'Telemetry_tag':telemetry_tag,
    'alarm_id':alarm_id,
    'state':state
}

print(result)


# valid_alarm_states = ['Active', 'Clear', 'OnMon', 'OffMon']

# def parse_message(line):
    
    
    
    
# the telemetry daa will emits the dtaa in an unorders and unsrucued format for formatting the dtaa
valid_alarm_states = ['Active', 'Clear', 'OnMon', 'OffMon']

# valid_alarm_states = {"active", "inactive", "cleared"}  # Define this globally or pass it in

def parse_message(line):
    # Clean and split the line
    raw = line.strip()
    print("Raw line:", raw)

    parts = raw.split()
    print("Split parts:", parts)

    # Example expected format:
    # ['[ALARM_EXECUTION_STATUS]:', 'active', '1767792447']
    if len(parts) >= 3 and parts[1] in valid_alarm_states:
        telemetry_tag = parts[0]
        state = parts[1]
        alarm_id = parts[2]  # assuming alarm ID is the 3rd item

        return {
            'telemetryTag': telemetry_tag,
            'alarmId': alarm_id,
            'state': state
        }

    return None



ssh = connect_ssh_to_controller(credentials)
print('the ssh connect has been established', ssh.get_transport().is_active())


transport =  ssh.get_transport()
channel = transport.open_session()
channel.exec_command('mosquitto_sub -t /tracestatus')
print(channel.active)


# import time

# latest_state = {}
# start =  time.time()


# while time.time() - start < 2:
#     # time will gimme the what is the time okay
#     # suppose lets say te channel is ready this channel will tellif it has has channel has ready or not
#     # recv ready is somethingw ihich will tell about the channel is ready or not
#     if channel.recv_ready():
#         # print('channel has data ready to read')
#         # strip and split()
#         # strip function isused to remove the front end and trailing spaces to clena the ine
#         # split dunftion is used to split the lines the in to messahes
#         output=channel.recv(4096).decode().strip()
#         print(output)
        
        
#         for line in output.splitlines():
#             print(line)
            
#             alarm = parse_message(line)
#             if alarm:
#                 try:
#                     alarm_id =  int(alarm['alarmId'])
#                     latest_state[alarm_id] =  alarm['state']
#                     print(f"stored: {alarm_id}->{alarm['state']}")
#                 except Exception as e:
#                     print('error parsing alarm id', e)
                    
#     else:
#         print('no data')
#         time.sleep(0.2)
        
#     print(latest_state)
    
    
# print('the stream is listenignthe data')
# transport = ssh.get_transport()
# channel = transport.open_session()
# channel.exec_command('mosquitto_sub -t /tracestatus')


# latest_state = {}
# print("latest_state", latest_state)


# while True:
#     if channel.recv_ready:
#         output = channel.recv(4096).decode().strip()
#         print(output)
#         for line in output.splitlines():
#             print(line)
#             alarm =  parse_message(line)
#             print(alarm)
            
#             if alarm:
#                 latest_state[alarm['telemetryTag']] =  alarm['state']
#                 print(latest_state)
                
            
#     else:
#         print('waiting for data')
#         time.sleep()
        
    
    
#     stategroups = defaultdict(list)
#     print(stategroups)
#     for name, state in latest_state.items():
#         print(latest_state)
#         if state in valid_alarm_states:
#             print(state)
#             stategroups[state].append(name)
#             print(stategroups)
            
            
#     print("---summary---")
#     print(f"timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
#     print('alarm counts')
#     for state in valid_alarm_states:
#         print(state)
#         count=  len(stategroups.get(state, []))
#         print(count)
    
#     for state in valid_alarm_states:
#         if state in stategroups:
#             print("this are the alarm states")
#             for alarm in stategroups[state]:
#                 print(alarm)
#     # printinng the footer
#     print('----------------------------')

                    
        
    
    
                    
# if __name__ == '__main__':
#     status =  get_controller_status()
#     print(status)


def stream_mqtt(ssh):
    """Subscribe to telemetry and print snapshot of all alarm states."""
    print("\nSubscribing to /tracestatus...")
    transport = ssh.get_transport()
    channel = transport.open_session()
    channel.exec_command("mosquitto_sub -t /tracestatus")

    latest_state = {}

    while True:
        if channel.recv_ready():
            output = channel.recv(4096).decode().strip()
            for line in output.splitlines():
                alarm = parse_message(line)
                if alarm:
                    latest_state[alarm["telemetryTag"]] = alarm["state"]

            # Group alarms by state
            state_groups = defaultdict(list)
            for name, state in latest_state.items():
                # Only include valid alarm states
                if state in valid_alarm_states :
                    state_groups[state].append(name)

            # Print summary with timestamp
            print("\n===== Controller Alarm Status =====")
            print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Print counts for each state
            print("\n-- Alarm State Counts --")
            for state in valid_alarm_states :
                count = len(state_groups.get(state, []))
                print(f"{state}: {count} alarms")
            
            # Print details for each state group
            for state in valid_alarm_states :
                if state in state_groups:
                    print(f"\n-- {state} Alarms --")
                    for alarm in state_groups[state]:
                        print(alarm)

            print("==================================\n")
            
            


if __name__ == "__main__":
    status = connect_ssh_to_controller(credentials)
    print(status)