
#爬取对应网站 解析数据
#建表
#去重入库

import sqlite3
from httpx_Client import safe_get
from bs4 import BeautifulSoup
from datetime import datetime

#建表
conn=sqlite3.connect("quote.db")  #连接
cursor=conn.cursor()   #光标

cursor.execute('''create table if not exists quotes (id integer primary key autoincrement,
content text not null,
author text not null,
url text not null unique,
created_at text)''')
conn.commit() #提交
#爬取网站
for page in range(1,11):
    if page ==1:
        url=f'https://quotes.toscrape.com/'
    else:
        url=f'https://quotes.toscrape.com/page/{page}'

    print(f'正在抓取第{page}页')

    try:
        res=safe_get(url)    #发起请求
        html=res.text
    except Exception as e:
        print(f'抓取第{page}页失败，错误{e}')
        continue
    soup=BeautifulSoup(html ,'html.parser')  #解析数据
    quotes=soup.find_all('div',class_='quote')   #找到标签是<div>的内容
    print(f'一共找到{len(quotes)}条名言')
    for quote in quotes:
        content=quote.find('span',class_='text').get_text(strip=True)
        author=quote.find('small',class_='author').get_text(strip=True)
        items_url=f'https://quotes.toscrape.com#{author}_{content[:30]}'  #用作者和内容生成唯一标识
        cursor.execute("select * from quotes where url = ?",(items_url,))
        exists=cursor.fetchone()  #用exists去承接判断，判断这个数据是否存在
        if exists:
            print(f'该网页数据已存在 {url},已去重')
        else:
            cursor.execute("insert into quotes (content,author,url,created_at) values (?,?,?,?)",(content,author,items_url,datetime.now().strftime("%Y-%m-%d %H-%M-%S")))
            #判断数据不存在，入库
            conn.commit()   #提交
            print(f'插入成功{author}_{content[:30]}...')

print("-------以下为当前数据库所有信息-------")
cursor.execute("select * from quotes")
for row in cursor.fetchall():
    print(row)

conn.close()
print("完成")




