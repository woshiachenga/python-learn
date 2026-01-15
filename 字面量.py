# print(555)
# print(-12.34)
# print("我今年xx了")

"""
 多行注释
 多行注释2
"""

# 如果没有变量接收，则""""""为注释，否则为变量
sth = """我是一段字符串"""
print(sth)
# 三引号可同时包围单双引号
doc = """今天看了"哈利波特"，有'斯内普'教授"""
print(doc)

print("我今年xx了")


# 变量
money = 50
print(money)
money = 100
print(money)
name = "张三"
print(name)

# 变量名
# 变量名只能包含字母、数字、下划线，不能包含特殊字符、空格
# 变量名不能以数字开头
# 变量名不能包含关键字 False不可以，false可以，但不推荐
# python中大小写敏感
# 英文建议全小写，多个单词使用_


# 字符串拼接
# 方式一：使用加号，仅能连接字符串+字符串，其他类型需转换
print("我叫" + name + "，我有" + str(money) + "元")
# 方式二：使用逗号(有空格，不推荐)
print("我叫",name,"，我有",money,"元")
# 方式三：使用格式化, %s占位表示字符串，%d占位表示整数，%f表示浮点数
# 精度：5d表示占5个位置，右对齐，.1f表示保留1位小数
# 我叫张三，我有  100元，我身高175.6
print("我叫%s，我有%5d元，我身高%.1f" % (name, money, 175.55)) 
message2 = "我是%s, 我今年%d岁，我有%s元" % (name, 18, money)
# 方式四：使用f-string
print(f"我叫{name}，我有{money}元")
print("-"*20) # 打印20个-号
# 扩展语法()，内部内容是整体
message = ("我是" + name +
           "，我有" + str(money) + "元")
print(message)


# 运算
print(money - 10)

money  = money-10-5
print(money)

# 类型：type(变量) 
# <class 'int'> 整型
print(type(money))
int_type = type(money)
print(int_type) # <class 'int'> 查看的是变量的类型
print(type(int_type)) # <class 'type'>
# python的变量没有类型，但python存储的数据是由类型的

# 转换类型
# int() 转换为整型
# float() 转换为浮点型
# str() 转换为字符串
print(int(123.45)) #123 会丢失精度
print(float(123))  #123.0

# 计算
# + - * /
# / 9/2 = 4.5
# // 整除 9//2 = 4，9.0//2=4.0
# % 取余 9%2 = 1
# ** 幂 2**3 = 8
print(9.0%2) # 1.0


# 复合运算符
c = 10
c += 5 # c = c + 5

# python中默认六位小数
# 辅助符号m.n m表示总宽度，n表示小数位数
print("%.2f" % 3.1415926) # 3.14
print("%.4f" % 3.1)        # 3.1000(小数四舍五入)
print("%f" % 3.1)     # 3.100000
print("%5d" % 32) #    32, 占5位，右对齐
print("%-5d" % 32) # 32   , 占5位，左对齐

# 11.345 自身宽度为6，保留2位小数后宽度为7
print("%7.2f" % 11.345) #   11.35
print("%-8.2f" % 11.345) # 11.35

# 练习   
age = 11
print("%3.2岁"%age) #  11