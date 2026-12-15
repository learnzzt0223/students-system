import urllib
from base64 import decode
from urllib import response

#import requests
# url="https:/"
# params={"wd":"python零基础入门教程"}
# response=requests.get(url,params=params)
# print(response.status_code)
# print(response.text[:500])
# url="https://picx.zhimg.com/v2-792731f49be13733932eefbd051d6a09_r.jpg?source=2c26e567"
# headers={
#     "User-Agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36"
# }
# response=requests.get(url,headers=headers)
# print(response.status_code)  #查看响应状态
# with open("jap","wb")as f:
#     f.write(response.content)
# import requests
# name=input("请输入关键字:")
# kd={'wd':name}
# url='https://www.baidu.com/s'
# headers={
#     'User-Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
# }
# response=requests.get(url,headers=headers,params=kd)
# response.encoding='utf-8'
# print(response.status_code)
# print(response.text[:200i
#import  requests
# url='https://tieba.baidu.com/'
# word=input("请输入你需要浏览的内容关键字：")
# page=input(int("请输入你要查询的页数："))
# kw={
#     'kd':word
# }
# headers={
#   'User-Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
#  }
# for i in(page):
#     pn=i*50
# response=requests.get(url,headers=headers,params=kw)
# print(response.status_code)
# with open('mp4','wb')as f:
#     f.write(response.content)


# 金山翻译POST请求


# from urllib.parse import unquote
# print(unquote('%E5%AD%A6%E4%B9%A0'))
# url=('https://alicoccdncnc-hd.inter.71edge.com/qpdxv/other/20261207/92/b9/463b152b3d19a5b96d6b25dd767a6ca3.f4v?dis_dz=CNC-GuangDong_ShenZhen&dis_st=91&qdv=3&src=iqiyi.com&dis_dx=1&dis_hit=0&dis_tag=01010000&random=1&rand_hash=0&uuid=240884563207f0d76573f95c9c20ed28-1a25b632e74-39b&cross-domain=1&qd_tvid=&qd_p=&qd_did=&qd_tm=1796829556000&pv=0.1&qd_index=&qd_src=&qd_vip=&qd_uid=&qd_k=&qd_vipres=&cphc=arta'
#      )
# try:
#     headers={
#      'User-Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
#      ,'Referer':'https://www.iqiyi.com/'
#     }
#     response=requests.get(url,headers=headers)
#     print(response.status_code)
#     with open('aiqiyi.mp4','wb')as f:
#         f.write(response.content)
# except Exception as e:
#     print(f'错误{e}')






# import time
# header={
#     'User-Agent':.0 '(Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36',
#      'Referer':'httpsMozi/5lla://m.douban.com/'
# }
# url_list=['https://img3.doubanio.com/view/photo/l/public/p2937455902.webp','https://img2.doubanio.com/view/photo/l/public/p2937582871.webp'
#           ,'https://img9.doubanio.com/view/photo/l/public/p2937005685.webp','https://img9.doubanio.com/view/photo/l/public/p2937005684.webp',
#           'https://img3.doubanio.com/view/photo/l/public/p2937005683.webp','https://img3.doubanio.com/view/photo/l/public/p2936994370.webp','https://img3.doubanio.com/view/photo/l/public/p2937599529.webp',
#           'https://img3.doubanio.com/view/photo/l/public/p2937599530.webp','https://img3.doubanio.com/view/photo/l/public/p2937599533.webp']
# for i,url in enumerate(url_list):
#     try:
#         response=requests.get(url,headers=header,timeout=15)
#         print(response.status_code)
#         filename=f'douban_{i}.webp'
#         with open(filename,'wb')as f:
#             f.write(response.content)
#         print(f'下载成功{filename}')
#         time.sleep(2)
#     except Exception as e:
#         print(f'下载失败{url},错误{e}')

# from playwright.sync_api import sync_playwright
#
# with sync_playwright() as p:
#     browser = p.chromium.launch(
#         headless=False,
#         args=[
#             "--no-sandbox",
#             "--disable-extensions",
#             "--disable-gpu",
#         ]
#     )
#     page = browser.new_page()
#     page.goto("https://www.baidu.com")
#     print("页面标题：", page.title())
#     page.wait_for_timeout(3000)
#     browser.close()


#from playwright.sync_api import sync_playwright
import tempfile
import time
from xmlrpc import client

#rom DrissionPage import ChromiumPage, ChromiumOptions

# import requests
# import time
#
# num=1
# url=('https://api.vvhan.com/api/wallpaper/acg')
# headers={
#     'User-Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
# }
# try:
#     response=requests.get(url,headers=headers,timeout=15)
#     data=response.json()
#     print(data)
# #         wink_URL=item['thumbnailUrl']
# #     wink_res=requests.get(wink_URL,headers=headers,timeout=15)
# #     with open(f'{num}.png','wb')as f:
# #         f.write(wink_res.content)
# #         num+=1
# #     print(f'成功下载{num}.png')
# #     time.sleep(0.3)
# except Exception as e:
#  prin
# import requests
#
# # 我们自己手动写一段json数据，模拟接口返回，相当于服务器给你的数据
#
# headers={
#     'User-Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
# }
# url='https://spa1.scrape.center/api/movie/?limit=10&offset=0'
# try:
#     response=requests.get(url,headers=headers,timeout=15)
#     data=response.json()
#     print(data)
# except Exception as e:
#     print(f'下载失败，错误{e}')


# import requests
# url='https://baidu.com'
# headers={
#     'User-Agent':'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Mobile Safari/537.36'
# }
# response=requests.get(url,headers=headers)
# print(response.text[:200])



import httpx
import time
transport=httpx.HTTPTransport(retries=2)
client=httpx.Client(

)





