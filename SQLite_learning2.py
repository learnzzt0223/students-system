import sqlite3
#建表
#插入
#更新
#删除
conn=sqlite3.connect("SQLite_learning2.db")  #连接
cursor=conn.cursor()  #光标

#虚拟数据
date=[
    ("第一篇","https://example.com/1","12-20"),
    ("第二篇","https://example.com/2","12-20"),
    ("第二篇","https://example.com/3","12-20")
]

#建表
cursor.execute('''create table if not exists articles(id integer primary key autoincrement,title text not null,url text not null unique,created_at text)''')

#插入数据
cursor.executemany("insert or ignore into articles (title,url,created_at) values (?,?,?)",date)
conn.commit()
print("----查看所有数据----")
cursor.execute("select * from articles")
for row in cursor.fetchall():
    print(row)
print("----以id查询----")
cursor.execute("select * from articles where id = 2")
print(cursor.fetchone())

print("----以url查询----")
cursor.execute("select * from articles where url = ?",("https://example.com/1",))
print(cursor.fetchone())

print("----以时间查询----")
cursor.execute("select * from articles where created_at = ?",("12-20",))
print(cursor.fetchall())

#更新数据
print("----更新文件----")
cursor.execute("update articles set title = ? where id = 2",("被修改的第二篇",))
conn.commit()
cursor.execute("select * from articles where id = 2")
print(cursor.fetchone())

#删除文件
print("----删除文件----")
cursor.execute("delete from articles where id = 3")
conn.commit()
cursor.execute("select * from articles")
for row in cursor.fetchall():
    print(row)


#去重
#先用新变量衔接新数据，用if语句判断新数据是否存在，存在的话就不插入，不存在就插入
new_title="这是第四篇"
new_url="https://example.com/4"
new_created_at="12-20"
cursor.execute("select * from articles where url = ?",(new_url,))
result=cursor.fetchone()
if result:
    print("该数据已存在，去重")
    print(result)
else:
    cursor.execute("insert into articles (title,url,created_at) values (?,?,?)",(new_title,new_url,new_created_at))
    conn.commit()
    print("插入成功")
    cursor.execute("select * from articles")
    print("当前数据库的数据如下")
    for row in cursor.fetchall():
        print(row)








