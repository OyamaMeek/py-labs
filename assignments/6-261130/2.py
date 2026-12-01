# 默认参数被顶掉
# 描述：定义函数 greet(name, greeting='Hello')，
# 返回字符串 greeting + ' ' + name。
# 分别以如下三种方式调用并输出结果，要求每行一个：
# (1) 只传 name='Tom'；(2) 传 name='Tom',
# greeting='Hi'；(3) 用关键字参数 greeting='Hey'
# , name='Tom'。
# 输入格式：无输入。
# 输出格式：输出三行，依次为三种调用的返回值。
# 样例输入：（无输入）
# 样例输出：Hello Tom
# Hi Tom
# Hey Tom
def greet(name, greeting='Hello'):
    return greeting + ' ' + name

print(greet(name='Tom'))
print(greet('Tom', 'Hi'))
print(greet(name='Tom', greeting='Hey'))