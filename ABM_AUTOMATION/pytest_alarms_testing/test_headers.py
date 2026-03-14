import requests
import pytest
class Testheaders:
    def testheaders(self):
        url = 'https://cdn.jsdelivr.net/gh/prebid/currency-file@1/latest.json'
        res =  requests.get(url)
        assert res.status_code == 200, 'wron status code'
        assert res.headers['Content-Encoding'] == 'br', 'wrong code'
        all_headers =  res.headers
        print("all headers: ", all_headers)
            