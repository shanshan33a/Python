#print("Hello 33")

"""
# 定义变量
name = "汪汪"
age = 18
height = 1.70
is_beautiful = True

# 打印变量和类型
print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_beautiful, type(is_beautiful))

# 类型转换
num = "123"
new_num = int(num)+20
print(new_num, type(new_num))


#算术运算+逻辑运算
a = 15
b = 4
shang = a//b
yushu = a%b
print("shang:",shang)
print("yushu:",yushu)

print("shang>2:",shang>2)
print("yushu>2:",yushu>2)



#输入与输出

a = int(input("请输入一个数字: "))
b = int(input("请输入一个数字: "))
sum = a+b
print("sum:",sum)


#字符串相关操作
s =input("请输入一句话 ")
s = s.strip()
print ("字符串长度：",len(s))
print ("小写字母：",s.lower())
print("分割后：",s.split(" "))


#if判断
num = int(input("请输入一个数字: "))
if num > 0 :
    print("正数")
elif num < 0 :
    print("负数")
else:
    print("零")


#循环求和
sum =  int(0)
for i in range(1,101):
    sum += i
print("1到100的和：",sum)



#打印所有偶数
for i in  range(1,21) :
    if i % 2 == 0 :
        print(i)


#列表
shengxiao = ["鼠","牛","虎","兔","龙"]
shengxiao.append("蛇")
shengxiao.remove("鼠")
print(shengxiao)



#元组
t = (5, 3, 3)
print(t[1])
for i in t:
    print(i)


#函数
from unittest import result


def Judge(a):
    if a > 0 :
        if a%2 == 0:
            return True
        else:
            return False
    else: 
        return

num = int(input("请输入一个正整数："))
result = Judge (num)
if result == True:
    print ("偶数")
elif result == False:
    print ("奇数")
else:
    print ("该数非正整数")



#创建字典存储 3 位同学的姓名和分数，遍历输出每位同学的姓名与分数，并计算平均分。
from os import name


score_dict= {"张三":90,"李四":95,"王武":99}

print("** 学生成绩列表 **")
for name ,score in score_dict.items():
    print(f"姓名：{name}，分数:{score}")

total = sum (score_dict.values())
avg = total / len(score_dict)

print(f"\n总分：{total}")
print(f"\n平均分：{avg:.1f}")



# 列表去重（经典用法）
lst = [5,3,8,3,5,9,8]
new_lst = list(set(lst))
print(new_lst)



#接收用户输入一段英文，将其中所有 a 替换为 A，并判断字符串是否以 hello 开头。

s= input("请输入一句英文：")

print(s.replace("a","A"))
print(s.startswith("hello"))



#编写函数，使用不定长参数，计算任意多个数字的乘积并返回。
def multiply_all(*args):
    mul = 1
    for i in args:
        mul *= i
    return mul

print(multiply_all(1,2,3))



#创建文件 写入 3 句座右铭，之后读取全部内容并打印。


with open("/Users/wushanshan/Documents/测试用例/test.docx","w",encoding="utf-8") as f:
    f.write("第四行\n")
    f.write("第五行\n")
    f.write("第六行")

with open("/Users/wushanshan/Documents/测试用例/test.docx","r",encoding="utf-8") as f:
    content = f.read()
    print(content)


#尝试打开一个不存在的文件，使用异常捕获并提示「文件未找到」。

try:
    with open("/Users/wushanshan/Documents/测试用例/test.docx","r",encoding="utf-8") as f:
        content = f.read()
        print(content)

except FileNotFoundError:
    print("文件未找到")
else:
    print("代码正常执行")
finally:
    print("均正常执行")


#使用 random 模块，随机生成 5 个 1~50 之间的整数并打印。
import random
for i in range(1,6):
    print(random.randint(1,50))
    i += 1


#定义一个 Dog 类，拥有名字、品种两个属性，定义 bark() 方法输出 “汪汪叫”，实例化两个狗狗对象并调用方法。
class Dog:
    def __init__(self,name,kind) :
        self.name = name
        self.kind = kind
        pass

    def bark(self):
        print(f"{self.kind}小狗{self.name}汪汪叫!")

dog1 = Dog("旺财","中华田园犬")
dog1.bark()

dog2 = Dog("团子","泰迪")
dog2.bark()


#用列表推导式生成 1~20 中所有能被 3 整除的数字
squares = [i for i in range(1,21) if i % 3 == 0]
print(squares)


#用字典推导式，将列表 ["apple", "banana", "orange"] 转为「键为单词、值为单词长度」的字典
lst = ["apple", "banana", "orange"]
squares_dict ={i: len(i) for i in lst}
print (squares_dict)


#给定列表 [3, 1, 4, 1, 5, 9, 2, 6]，使用 sorted + lambda 按元素的倒数从小到大排序。
lst = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_lst = sorted(lst, key=lambda x: x , reverse=False)
print(sorted_lst)


#定义一个 Animal 父类（包含 name 属性和 eat() 方法），再定义 Cat 子类继承 Animal，新增 catch_mouse() 方法，实例化对象并调用所有方法。

#父类
from xxlimited import foo


class Animal:
    def __init__(self, name, food):
        self.name = name
        self.food = food
    
    def eat(self):
        print(f"{self.name}爱吃{self.food}")

#子类继承父类
class Cat(Animal):
    def __init__(self, name, food):
        super().__init__(name, food)
    
    def catch_mouse():
        print(f"还会抓老鼠")

#实例化子类
cat = Cat("团子","鱼")
cat.eat()
Cat.catch_mouse()


#使用 os 模块判断当前目录下是否存在 note.txt 文件，存在则打印 “文件存在”
#使用 datetime 模块计算今天距离 2025 年 1 月 1 日 还有多少天
import os
import datetime

file_path = "./note.txt"
print(file_path)
if os.access(file_path, os.F_OK):
    print("文件存在")
else:
    print("文件不存在")

now = datetime.datetime.now()
today = now.strftime("%Y-%m-%d")  #strftime（string format time）：作用是把日期对象格式化为字符串，调用者必须是 datetime / date 对象。
print(today)
#strptime（string parse time）：作用是把字符串解析为日期对象，才是用来处理「字符串转日期」的工具。
target_time = datetime.datetime.strptime("2027-01-01","%Y-%m-%d")
days = (target_time.date()-now.date()).days
print(days)

# 直接构造 date 对象，省去字符串解析步骤
now = datetime.date.today()
target = datetime.date(2025, 1, 1)
days = (target - now).days
print(days)


"""
#给定字符串 "今天是2024-05-20，明天是2024-05-21"，使用正则提取出所有的日期。
import re

text = "今天是2024-05-20，明天是2024-05-21"
date = re.findall(r"\d{4}+-\d{2}+-\d{2}",text)
if date:
    print("日期：",date)