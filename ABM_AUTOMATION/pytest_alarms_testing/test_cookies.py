import requests
import pytest


class Testrequests:
    def test_cookies_in_response(self):
        url = 'https://www.google.com/complete/search?q&cp=0&client=gws-wiz-serp&xssi=t&gs_pcrt=2&hl=en-IN&authuser=0&pq=revathi%20brungi&psi=O75saZypC_aD4-EPvNyroQE.1768734269549&dpr=1.5&nolsbt=1'
        res = requests.get(url)
        assert  res.status_code == 200, 'wrogly calling the data'
        all_cookies = res.cookies
        cookies =  res.cookies.get_dict()
        # print(cookies)
        # print('all_cookies', all_cookies)
        print('cookies', cookies)
        # assert 'mycookie' in cookies
        # assert cookies['cookie'] == 'testvalue'
        # assert 'AEC' in all_cookies, 'no found aec'
        # assert all_cookies.get('AEC') is not None, 'AEC is none'
        for key, value in all_cookies.items():
            print(f'{key}: {value}')
        

        