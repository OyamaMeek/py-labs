# 局部变量与全局变量
# 描述：已有全局变量 counter = 5。定义函数 increase()，
# 在其内部使用 global 声明并把 counter 加
#  1，同时打印函数内部的 counter；定义函数 shadow()
#  在其内部给 counter 赋值为 10（不声明 global ）
#  并打印函数内部的 counter（此操作不改变全局变量）。主程序
# 依次调用 increase()、shadow()，最后打印全局 counter。
# 输入格式：无输入。
# 输出格式：输出三行整数，分别为 increase 内部值、shad
# ow 内部值、最终全局值。
# 样例输入：（无输入）
# 样例输出：6
# 10
# 6
counter = 5

def increase():
    global counter
    counter += 1
    print(counter)

def shadow():
    counter = 10
    print(counter)

increase()
shadow()
print(counter)