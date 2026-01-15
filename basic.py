s1 = 72
s2 = 85
r = (s2 - s1) / s1 * 100
print(f"{r: .1f}%")
# %f占位，.1表示小数点后一位，%%表示输出%符号
print("%.1f%%" % r)

# list 列表，可变数组
list1 = [1, 2, 3, 4, 5]
len(list1)  # 长度
list1[0]  # 索引，IndexError索引不能越界
list1[-1]  # 负数索引，从后往前数，-1表示最后一个元素
list1.append(6)  # 追加元素
list1.insert(1, 1.5)  # 在索引1处插入元素 [1, 1.5, 2, 3, 4, 5, 6]
list1.pop()  # 删除并返回最后一个元素
list1.pop(1)  # 删除并返回索引1处的元素
list1[2] = 10  # 修改索引2处的元素
print(list1)

# tuple 元组，不可变数组
tuple1 = (1, 2, 3, 4, 5)
tuple2 = ()  # 空元组
tuple3 = (1,)  # 只有一个元素的元组，必须加逗号
tuple4 = 1  # 不是元组，是整数1
len(tuple1)
tuple1[0]
# tuple1[0] = 10 # TypeError 元组不支持修改元素

# 练习
L = [
    ["Apple", "Google", "Microsoft"],
    ["Java", "Python", "Ruby", "PHP"],
    ["Adam", "Bart", "Bob"],
]

# 打印Apple:
print(L[0][0])
# 打印Python:
print(L[1][1])
# 打印Bob:
print(L[2][2])

# if 条件判断
# 满足条件即执行，后续elif和else不再执行
age = 3
if age >= 18:
    print("adult")
elif age >= 6:
    print("teenager")
else:
    print("kid")

# 练习
"""
小明身高1.75，体重80.5kg。请根据BMI公式（体重除以身高的平方）帮小明计算他的BMI指数，并根据BMI指数：

低于18.5：过轻
18.5-25：正常
25-28：过重
28-32：肥胖
高于32：严重肥胖
"""
height = 1.75
weight = 80.5
bmi = weight / (height**2)
if bmi < 18.5:
    print("过轻")
elif bmi < 25:
    print("正常")
elif bmi < 28:
    print("过重")
elif bmi < 32:
    print("肥胖")
else:
    print("严重肥胖")

# match 匹配
# _ 表示通配符，类似else
score = "B"
match score:
    case "A":
        print("优秀")
    case "B":
        print("良好")
    case "C":
        print("及格")
    case _:
        print("不及格")
# 复杂匹配
age = 16
match age:
    case x if x < 10:
        print(f"<10 years old: {x}")
    case 10 | 11 | 12:
        print("10-12 years old")
    case _ if age < 18:  # 如果age小于18
        print("teenager")
    case _:
        print("adult")

# 循环
names = ["Michael", "Bob", "Tracy"]
for name in names:
    print(name)

sum = 0
for x in range(10):
    sum = sum + x
print(sum)

sum = 0
n = 99
while n > 0:
    sum = sum + n
    n = n - 2
    print(sum)

L = ["Bart", "Lisa", "Adam"]
for name in L:
    print(f"Hello, {name}!")


# dict 字典
# list不可作为key，因为list是可变的，而dict要求key必须是不可变的
# str和int是不可变的，可以作为key
d = {"Michael": 95, "Bob": 75, "Tracy": 85}
d["Michael"]  # 通过key获取value
d["Adam"] = 67  # 添加key-value
d["Bob"] = 78  # 修改key对应的value
"Thomas" in d  # 检查key是否存在，返回True或False
d.get("Thomas")  # key不存在时返回None
d.get("Thomas", -1)  # 获取key对应的value，key不存在时返回默认值-1
d.pop("Bob")  # 删除key-value，并返回value 75


# set 集合
# set和dict类似，也是一组key的集合，但不存储value
# set中的key是不重复的
s = set([1, 2, 3])  # 创建set {1, 2, 3}
s = {1, 1, 2, 2, 3, 3}  # 重复元素会被自动过滤
print(s)  # 输出{1, 2, 3}
s.add(4)  # 添加元素
s.add(4)  # 添加重复元素不会报错，但不会添加成功
s.remove(4)  # 删除元素
s1 = set([1, 2, 3])
s2 = set([2, 3, 4])
s1 & s2  # 交集 {2, 3}
s1 | s2  # 并集 {1, 2, 3, 4}

# list可变，str不可变
list = ["c", "b", "a"]
list.sort()  # 对list进行排序，修改了原list
print(list)  # ['a', 'b', 'c']

str = "abc"  # str变量的内容不是"abc"，而是指向了"abc"字符串对象的引用。
str.replace("a", "A")  # 替换字符串，返回一个新的字符串，原str没有变化
print(str)  # abc
str = str.replace("a", "A")
print(str)  # Abc
