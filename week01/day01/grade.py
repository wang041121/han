# -*- coding: utf-8 -*-
"""阶段一 第 1 天：输入 0-100 的分数，按等级输出。"""

score_text = input("请输入 0-100 的分数：")

try:
    score = float(score_text)
except ValueError:
    print("输入的不是数字，请重新运行并输入 0-100 之间的数字。")
    raise SystemExit(1)

if score < 0 or score > 100:
    print("分数应在 0-100 之间")
elif score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("不及格")

