起点：环境搭建（Python + venv + hello.py）
  │
  ├─ ① Git 基础：add / commit / push 三件套
  │     └─ 衍生：git add -A 与 git add . 的区别
  │
  ├─ ② 虚拟环境的本质
  │     ├─ venv 是一次性工具箱，删了随时重建
  │     └─ 本地 venv 已删 → python -m venv venv 原地复活
  │
  ├─ ③ 误传 venv 到 GitHub 的清理
  │     ├─ git rm -r --cached venv（解除追踪，不动本地文件）
  │     ├─ .gitignore 只对"未被追踪"的文件生效
  │     └─ 报错 pathspec did not match = Git 本来就没追踪它，跳过即可
  │
  ├─ ④ 网络层排查：Connection was reset
  │     ├─ 本质：GitHub 连接被重置（国内常见），不是操作错误
  │     ├─ 排查顺序：重试 → 浏览器测试 → 代理配置 → 换时段
  │     └─ 关键认知：commit 在本地，push 失败代码不丢
  │
  ├─ ⑤ README.md 的维护
  │     ├─ 修改：本地改 + 提交，或网页铅笔图标直接编辑
  │     └─ 删除：彻底删 vs git rm --cached 只从远程移除
  │
  ├─ ⑥ 学习计划对齐
  │     └─ 16 周计划表 → 第 1 周还差：语法基础、猜数字游戏、README、每日笔记
  │
  └─ ⑦ 对 AI 工具的认知（元认知）
        ├─ 对话上下文有限，聊久了早期内容会被截断
        └─ 解法：用"每日笔记"做外部长期记忆，新会话开头喂背景