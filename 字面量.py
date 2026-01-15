# print(555)
# print(-12.34)
# print("我今年xx了")

"""
 多行注释
 多行注释2
"""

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
# 变量名不能包含关键字

# 字符串拼接
# 方式一：使用加号
print("我叫" + name + "，我有" + str(money) + "元")
# 方式二：使用逗号(有空格，不推荐)
print("我叫",name,"，我有",money,"元")
# 方式三：使用格式化
print("我叫%s，我有%d元" % (name, money))
# 方式四：使用f-string
print(f"我叫{name}，我有{money}元")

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
