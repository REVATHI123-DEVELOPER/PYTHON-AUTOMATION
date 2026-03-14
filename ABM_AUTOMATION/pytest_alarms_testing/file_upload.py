# import requests

# class TestFileUploadDownload:
#     Base_url = 'http://localhost:8080'
#     file_1 = 'f1.txt'
#     file_2 = 'f2.txt'
    
    
#     def test_upload_single_file(self):
#         with open(self.file_1, 'rb') as file:
#             files = {'file':file}
#             res =  requests.post( url: f"{self.baseurl}/uploadfilr", files = files)

            
#         assert res.status_code == 200, 'upload_failes'
#         data = res.json()
#         assert   data['filename'] == 'test1.txt', 'wrong filr name'
#         print(data)
        
        
#     def test_upload_multiples(self):
#         with open(self.file_1, 'rb') as file, open(self.file_2) as f:
#             files = {'file':file}
#             res = requests.post(url: f"{self.BaseUrl}/uplodfile", files = files)
#         assert res.status_code == 200, 'upload file'
#         data  = res.json()
#         assert data['filename'] == 'test.txt', 'wrn flr name encoded'
#         print(data)
        
#     def test_download(self):
#         filename = 'test1.txt'
#         # while downloading any file just make sure that baseurl and endpoint is corect
#         # after that uploadmultiple files and then the endpunt also shoul be correct
#         # then i have to go for the file
#     res  =  requests.get(url: f'{self.baseurl}/uploadmultiplefiles', files = filename)
#     output_path = f'downloaded_ {filename}'
#     assert res.status_code == 200, 'wrong status code '
#     with open('output_path', 'wb') as f:
#         f.write(res.content)
        
        