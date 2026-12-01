# 自定义函数计算圆与矩形
# 描述：定义函数 circle_area(r) 返回圆面积（π 取 
# 3.14159），定义 rect_area(w, h) 返回矩形面
# 积。主程序读取命令，按命令调用相应函数并输出两位小数结果。命令格式
# 为：'circle r' 或 'rect w h'。
# 输入格式：一行命令，为 'circle' 加一个浮点数 r，或 '
# rect' 加两个浮点数 w h。
# 输出格式：输出一个保留两位小数的面积值。
# 样例输入：circle 2
# 样例输出：12.57

#Python 没有 define 关键字？才听说
#define Pi=3.14159
Pi = 3.14159
def circle_area(r):
    return Pi * r * r

def rect_area(w, h):
    return w * h

command = input().split()
if command[0] == 'circle':
    r = float(command[1])
    print(f"{circle_area(r):.2f}")
elif command[0] == 'rect':
    w = float(command[1])
    h = float(command[2])
    print(f"{rect_area(w, h):.2f}")