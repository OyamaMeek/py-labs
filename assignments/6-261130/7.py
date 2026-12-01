# 密码生成与强度检测
# 描述：编写函数 strength(pwd)，用于计算密码的强度分。
# 密码长度 ≥ 8 得 2 分，包含小写英文字母、大写英文字母、数字
# 、符号（!@#$%^&*）各得 1 分，每项只计分一次，返回总分（
# 范围 0～6）。主程序读取待检测的密码，调用函数计算并输出密码的强
# 度分。
# 输入格式：一行字符串 pwd，表示待检测的密码（长度为 0～30，
# 仅包含大小写英文字母、数字及符号 !@#$%^&*）。
# 输出格式：一行整数，表示密码的强度分。
# 样例输入：
# Hello123!
# 样例输出：
# 6


def strength(pwd):##pwd不是显示当前路径吗
        lower = upper = digit = symbol = 0

        for c in pwd:
            if c.islower():
                lower = 1
            elif c.isupper():
                upper = 1
            elif c.isdigit():
                digit = 1
            elif c in '!@#$%^&*':
                symbol = 1
        score = lower + upper + digit + symbol
        if len(pwd) >= 8:
            score += 2
        return score

    # if len(pwd) >= 8:
    #     score += 2
    # if any(c.islower() for c in pwd):
    #     score += 1
    # if any(c.isupper() for c in pwd):
    #     score += 1
    # if any(c.isdigit() for c in pwd):
    #     score += 1
    # if any(c in '!@#$%^&*' for c in pwd):
    #     score += 1
#     return score
pwd=input()
print(strength(pwd))