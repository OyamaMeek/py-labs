# 返回多值的最大值最小值
# 描述：编写函数 min_max(nums)，接收一个列表，返回该列
# 表中的最小值与最大值（以元组形式返回）。若列表为空，则返回 (No
# ne, None)。在主程序中接收若干整数并调用该函数。
# 输入格式：第一行一个整数 m（0 ≤ m ≤ 100）表示数字个数
# ，第二行 m 个用空格隔开的整数（若 m=0 则第二行为空）。
# 输出格式：输出一行，格式为“min max”；若列表为空，输出“N
# one None”。
# 样例输入：5
# 3 1 4 1 5
# 样例输出：1 5
def min_max(nums):
    #opus5.5说是这两行用来处理空列表：如果 nums 里没有数字，
    # 就直接返回 (None, None)，函数到此结束。

    if not nums:
        return (None, None)
    return (min(nums), max(nums))

m = int(input())
list1 = []

if m > 0:
    for num in input().split():
        list1.append(int(num))
minimum, maximum = min_max(list1)
print(minimum, maximum)
