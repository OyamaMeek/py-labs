# 用 lambda 按成绩排序
# 描述：给定若干学生的姓名和成绩，使用 lambda 作为 sort
# ed 的 key 参数，按成绩从高到低排序；若成绩相同，按姓名升序
# 。输出排序后的姓名列表。
# 输入格式：第一行一个整数 n（1 ≤ n ≤ 100）。接下来 n
#  行，每行“姓名 成绩”，姓名不含空格，成绩为整数。
# 输出格式：输出一行，按指定顺序排列的姓名，用空格分隔。
# 样例输入：4
# alice 80
# bob 95
# carol 80
# dave 60
# 样例输出：bob alice carol dave
num=int(input())
students=[]
for i in range(num):
    name, score = input().split()
    students.append((name, int(score)))
students.sort(key=lambda x: (-x[1], x[0]))
for student in students:
    print(student[0], end=' ')