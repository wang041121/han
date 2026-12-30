# -*- coding: utf-8 -*-
"""阶段一 第 1 天：环境、第一个程序与条件判断。"""

import datetime
import sys

# 1) 打印姓名、今天的日期和 Python 版本
print("姓名：han")
print("今天日期：", datetime.date.today())
print("Python 版本：", sys.version.split()[0])

# 2) 五组类型转换验证
print("-" * 30)
print("int(\"17\") + 3 =", int("17") + 3)      # 字符串转整数后相加 -> 20
print("str(17) + \"岁\" =", str(17) + "岁")    # 数字转字符串后拼接 -> 17岁
print("int(3.9) =", int(3.9))                  # 浮点转整数会截断小数 -> 3
print("float(\"2.5\") =", float("2.5"))        # 字符串转浮点 -> 2.5
print("bool(\"\") =", bool(""), " bool(\"a\") =", bool("a"))  # 空字符串假，非空真

