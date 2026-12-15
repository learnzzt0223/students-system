from enum import verify
from urllib import response

import httpx
import time

from bs4 import BeautifulSoup

from requests import ReadTimeout
from urllib3.util import url

client = httpx.Client(
    headers={
        'User_Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36',
        'Referer':'https://douban.com/'
    },
    timeout=15,
    verify=False,
    follow_redirects=True
)
def safe_get(url):
    try:
        response=client.get(url)
        print('状态码：',response.status_code)
        return response
    except ConnectionError:
        print('连接超时')
        return None
    except ReadTimeout:
        print('读取错误')
        return None
    except Exception as e:
        print(f'其他错误{e}')
        return None
if __name__=='__main__':
        url='https://books.toscrape.com/'
        res=safe_get(url)
        if res:
            soup=BeautifulSoup(res.text,'html.parser')
            items=soup.find_all('article',class_='product_pod')
            result=[]
            for item in items:
                title=item.h3.a['title']
                price=item.find('p',class_='price_color').text
                result.append({'书名':title,'价格':price})
                for r in result:
                    print(r)
