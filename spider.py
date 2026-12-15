from urllib import response

import requests
url='https://baidu.com/'
headers={
'User_Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
}
response=requests.get(url,headers=headers)
print(response.text[:200])



