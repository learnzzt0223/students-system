#创建信息录用程序
# 1.添加信息
#  添加前判断当前信息是否存在重复
# 2.修改信息
# 3.查询信息
# 4.全部信息
# 5.删除信息
#  删除前判断信息是否存在
# 6.退出当前程序
import json
import csv


info=[]
def save():
    """保存:"""
    with open('students.json','w',encoding='utf-8')as f:
        json.dump(info,f,ensure_ascii=False,indent=2)

def load():
    '''读取：程序启动时，再把文件读回来'''
    global info
    try:
        with open('students.json','r',encoding='utf-8')as f:
            info=json.load(f)
    except FileNotFoundError:
        info=[]


def add_():    #添加成员
    new_id=input("请输入该成员的学号:")
    new_name=input("请输入成员的名字:")
    new_tel=input("请输入该成员的手机号:")
    #验证添加的名字是否重复
    for student in info:
        if new_name==student['name']:
            print(f"您添加的名字{new_name}已添加，或者重新输入")
            return
    student_dirt = {'id': new_id,
                           'name': new_name,
                           'tel': new_tel}
    info.append(student_dirt)
    print(f"添加成功，当前学员列表信息{student_dirt}")

    #删除成员信息
def del_():
    """删除学员信息"""
    del_name=input("请输入你要删除学员的名字：")
    for student in info:
        if del_name==student['name']:
            info.remove(student)
            print(f"已删除{student}的学员信息，当前剩余学员信息{info}")
            return
    print(f"未找到{del_name}的学员信息,请重新确认需要删除的学员信息")

#修改学员信息
def xiugai():
    '''修改学员信息'''
    xiugai_name=input("请输入你要修改的学员姓名：")
    for student in info:
        if xiugai_name==student["name"]:
            student['id']=input("请输入该学员的新id：")
            student['tel']=input("请输入需要修改的新手机号")
            print(f"修改成功，当前学员信息{student}")
    print(f"未查询到{xiugai_name}可以修改的学员信息")

   #查询学员信息
def find_():
    find_name=input("请输入您要查询的学员姓名：")
    for student in info:
        if find_name==student['name']:
            print(f"查询到的学员信息如下\n"
                  f"该学员的id是{student['id']}\n"
                  f"该学员的电话号码是{student['tel']}")
            return
    print(f"未查询到{find_name}的学员信息,请重新再试")

#展示所有学员信息
def find_all():
    print("以下为所有学员信息")
    for student in info:
            print(
                  f"学号为{student['id']}"   
                  f"名字为{student['name']}"   
                  f"手机号码为{student['tel']}")

def export_csv():
    '''导出csv'''
    with open("student.csv",'w',newline='',encoding='utf-8-sig')as f:
        writer =csv.DictWriter(f,fieldnames=["id","name","tel"])
        writer.writeheader()
        writer.writerows(info)




load()

def info_print():
    print("    学生管理系统")
    print("="*20)
    print("1.添加学员")
    print("2.修改学员信息")
    print("3.查询学员信息")
    print("4.展示所有学员信息")
    print("5.删除学员信息")
    print("6.退出程序")
    print("7.导出csv文件")
    print("="*20)
    #退出程序要进行二次确认
while True:
    info_print()
    user_num=int(input("请输入你的执行序号（1~7)："))
    if user_num==1:
    #添加学员信息
        print("您选择了添加“添加学员信息”")
        add_()
        save()
    elif user_num==2:
    #修改学员信息
        print("您选择了“修改学员信息”")
        xiugai()
        save()
    elif user_num==3:
    #查询学员信息
        print("您选择了“查询学员信息”")
        find_()
    elif user_num==4:
    #展示所有学员信息
        print("您选择了“展示所有学员信息”")
        for _ in range(3):
            mima="88888888"
            user_mima=(input("请输入访问密码："))
            if user_mima==mima:
                find_all()
                break
            else:
                print("密码错误，请重新输入")
        else:
                print("密码错误过多，返回主菜单")
    elif user_num==5:
    #删除学员信息
        print("您选择了“删除学员信息”")
        del_()
        save()
    elif user_num==6:
    #退出程序
        answer=input("确认退出吗？yes/no：")
        if answer=="no":
            print("已返回程序")
        else:
            print("已退出程序")
            break
    elif user_num==7:
        print("您选择了‘导出csv数据’")
        print(f'以下为导出的出据{info}')
        if info:
            export_csv()
            print("导出中，请留意文件")
        else:
            print("当前学生信息库中暂无数据")
    else:
        print("请重新输入正确的执行序号（1~6）")