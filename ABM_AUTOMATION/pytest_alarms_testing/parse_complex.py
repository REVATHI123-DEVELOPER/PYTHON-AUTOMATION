import json
import pytest

@pytest.fixture
def json_res():
    with open(r'C:\Users\rbrungi\OneDrive - Buckman\Recordings\IOT_ALARMS_AUTOMATION\ABM_AUTOMATION\pytest_alarms_testing\complex_user_response.json', 'r') as f:
        return json.load(f)

# class TestParseComplexJsonResponse:
#     def test_user_details_validation(self, json_res):
#         assert json_res['status'] == 'success'

#         user_details = json_res['user']
#         assert user_details['id'] == 1001, 'wrong id'
#         assert user_details['name'] == 'Revathi Brungi', 'wrong name'
#         assert user_details['email'] == 'revathi.brungi@example.com', 'wrong email'

#         home_phone_no = user_details['phoneNumbers'][0]
#         assert home_phone_no['type'] == 'home', 'wrong detail'

#         geo_address = user_details['address']['geo']
#         assert geo_address['lng'] == -89.6501, 'wrong code'

#         preferences = user_details['preferences']
#         assert preferences['notificationsEnabled'] is True, 'notifications disabled'
#         assert preferences['theme'] == 'dark'

#     def test_recent_orders_validation(self, json_res):
#         recent_orders = json_res['recentOrders']

#         assert len(recent_orders) == 2, 'expected only 2 orders'

#         first_order = recent_orders[0]
#         assert first_order['orderId'] == 101, 'order mismatch'
#         assert first_order['totalAmount'] == 1226.49, 'total amount mismatch'

#         second_order = recent_orders[1]
#         assert second_order['orderId'] == 102, 'order mismatch'
        

#         items = first_order['items']
#         assert items[1]['name'] == 'Mouse', 'item name mismatch'
        
#     # validate second record details
#     # probably in na recent orders i have two dictionarie
#     # 1-> orcer1
#     # 2-> order 2
#     # by capturing h recentorder[1] i have to take
#         second_record = recent_orders[1]
#         assert len(second_order['items'])== 1, "tem count mismatach"
#         assert second_order['items'][0]['name']  ==  'Smartphone', 'item name mismatch'
#         assert second_order['items'][0]['price'] ==  799.99, 'price is wrong'
        
#     # def test_languages(self,json_res):
#     #     meta_data = json_res['metadata']
#     #     assert meta_data[0]['requestId'] == 'abc123xyz', 'wrong request id generated'
#     #     assert meta_data[0]['responseTime'] == 198, 'wron responsetime'
#     def test_preferences(self, json_res):
#         preferences = json_res['user']['preferences']
#         languages = preferences['languages']
#         assert len(languages) == 3
#         assert languages[0] == 'English'
#         assert languages[1] == 'Spanish'
#         assert languages[2] == 'French'
        
#     def meta_data_validtion(self, res_json):
#         metadata = self.res_json['meta']
#         assert metadata['requestId'] == 'abc123xyz', 'wrong request_id'
#         assert metadata['responseTime'] == 198, 'response_time_iswrong'
        
class TestParseComplexJsonResponse:
    def test_user_details_validation(self, json_res):
        assert json_res['status'] == 'success'
        
        user_details =  json_res ['user']
        assert user_details['id'] == 1001
        assert user_details['name'] == 'Revathi Brungi'
        assert user_details['email'] == 'revathi.brungi@example.com'
        
    def test_phoneNumbers(self, json_res):
        user_details = json_res['user']
        
        assert user_details['phoneNumbers'][0]['type'] == 'home', 'home is not correct'
        # assert user_details['phoneNumbers'][1]['number'] == 987-654-3210,'the number'
        
    def test_geo_location(self, json_res):
        user_details = json_res['user']
        
        assert user_details['address']['geo']['lat'] ==39.7817,'wrong latitide'
        assert user_details['address']['geo']['lng'] == -89.6501, 'longitude'
        
    def test_preferences(self, json_res):
        user_details = json_res['user']
        
        assert user_details['preferences']['notificationsEnabled'] is True, 'its not enables'
        assert user_details['preferences']['languages'][0] == 'English', 'english language'
        assert user_details['preferences']['languages'][1] == 'Spanish', 'spanish language'
        
    def test_recent_orders(self, json_res):
        orders = json_res['recentOrders']
        
        assert len(orders) == 2, "no wrong orders"
        
        
        # when there are two objects in an dictionary it should needs to go with an indexes
        # 0,1,2,3
        # 0-> 1st response, 2nd response
        first_order = orders[0]
        assert first_order['orderId'] == 101, 'wrong prder id'
        assert first_order['totalAmount'] == 1226.49, "total_amount"
        assert first_order['items'][0]['name'] == 'Laptop', 'this is the name of the laptop'
        assert first_order['items'][1]['name'] == 'Mouse'

        
        
    
        
        
    
    
        

        
    
    
        
    
