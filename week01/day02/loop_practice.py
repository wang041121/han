"""第 2 天练习：for / while 求 1~100 偶数和，以及九九乘法表。"""

# 写法一：for + if 筛偶数
total_for = 0
for i in range(1, 101):
    if i % 2 == 0:
        total_for += i

# 写法二：while 循环，计数器每次 +1（注意别忘更新计数器，否则死循环）
total_while = 0
i = 1
while i <= 100:
    if i % 2 == 0:
        total_while += i
    i += 1

print("for 求偶数和：", total_for)
print("while 求偶数和：", total_while)
print("两种结果一致：", total_for == total_while, "（应为 True，且都等于 2550）")

print()
print("九九乘法表：")
for a in range(1, 10):          # 外层控制行
    line = ""
    for b in range(1, a + 1):   # 内层控制列，第 a 行打印 a 个式子
        line += f"{b}x{a}={a * b:<2}  "
    print(line)

