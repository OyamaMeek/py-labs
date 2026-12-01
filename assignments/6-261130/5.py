# 递归求阶乘
# 描述：编写递归函数 fact(n)，返回 n 的阶乘。要求包含基例
#  n=0 或 n=1 返回 1。注意不要用循环实现。
# 输入格式：一行一个整数 n（0 ≤ n ≤ 20）。
# 输出格式：输出 n! 的整数值。
# 样例输入：5
# 样例输出：120
def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)

n = int(input())
print(fact(n))