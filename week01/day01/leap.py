# -*- coding: utf-8 -*-
"""阶段一 第 1 天：判断闰年。"""

year_text = input("请输入一个年份：")

try:
    year = int(year_text)
except ValueError:
    print("输入的不是整数年份。")
    raise SystemExit(1)

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} 是闰年")
else:
    print(f"{year} 是平年")

