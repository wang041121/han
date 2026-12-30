# 第 1 天：环境搭建与 Git 入门

## 今日产出
- 装好 Python、Git，建好 venv 虚拟环境，跑通第一个 `hello.py`
- 学会 `git add / commit / push` 三件套，把仓库推到 GitHub
- 配置 `.gitignore`，清掉误传的 venv 文件夹
- 搞清 `git log` 与 `git status` 的差别
- 笔记统一放进 `notes/` 目录，按 `dayN.md` 命名

## 学习主线（思维导图）

```text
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
  ├─ ⑥ 读懂 Git 的输出
  │     ├─ git log：看的是"本地提交历史"，不代表已推送
  │     ├─ git status：判断同步状态的正确工具
  │     └─ 分支指针：HEAD -> main 是本地，多了 origin/main 才是远程同步了
  │
  ├─ ⑦ 文件的整理与归档
  │     ├─ 笔记统一放 notes/ 目录，按 dayN.md 命名
  │     ├─ 移动未追踪文件：Move-Item 后 git add notes/
  │     └─ 日常新增笔记三步：add → commit → push
  │
  └─ ⑧ 对 AI 工具的认知（元认知）
        ├─ 对话上下文有限，聊久了早期内容会被截断遗忘
        └─ 解法：用"每日笔记"做外部长期记忆，新会话开头喂背景
```

## 笔记

### 1. Git 基础三件套

| 命令 | 作用 | 范围 |
| --- | --- | --- |
| `git add -A` | 暂存所有变动（新增/修改/删除） | 整个项目 |
| `git add .` | 暂存所有变动 | 仅当前目录及子目录 |
| `git add -u` | 只暂存已追踪文件的修改和删除 | 不含新文件 |
| `git commit -m "说明"` | 把暂存区内容存档为一次提交 | 本地 |
| `git push origin main` | 把本地提交同步到 GitHub | 远程 |

### 2. 虚拟环境 venv

- venv 是"一次性工具箱"，删了不影响源代码
- 重建：`python -m venv venv`，一条命令原地复活
- GitHub 上只该传 `requirements.txt`（`pip freeze > requirements.txt` 生成），对方 `pip install -r requirements.txt` 即可重建环境

### 3. 误传 venv 的清理

```bash
git rm -r --cached venv            # 解除 Git 追踪，本地文件保留
"venv/" | Add-Content .gitignore   # 写入忽略规则
git add .gitignore
git commit -m "移除误传的venv文件夹"
git push origin main
```

关键认知：
- `.gitignore` 只对**未被追踪**的文件生效；已提交的要先 `git rm --cached`
- 报错 `pathspec 'venv/' did not match any files` = Git 本来就没追踪它，跳过删除步骤即可

### 4. Connection was reset 排查

- 本质：GitHub 连接被重置，国内网络环境常见，不是操作错误
- 排查顺序：先重试 → 浏览器能否打开 GitHub → 检查代理配置 → 换个时段再试
- 关键认知：`commit` 已经存在本地，`push` 失败代码不会丢

### 5. README.md 的维护

| 操作 | 做法 |
| --- | --- |
| 修改（本地） | 本地编辑器改 → `git add README.md` → commit → push |
| 修改（网页） | GitHub 网页上点铅笔图标直接编辑，填说明后 Commit |
| 彻底删除 | 本地删文件 → `git rm README.md` → commit → push |
| 只从远程移除 | `git rm --cached README.md` → commit → push（本地文件保留） |

### 6. 读懂 Git 的输出

- `git log` 只反映**本地**提交历史，不能判断有没有推送；`git status` 才是看同步状态的正确工具
- 只看未推送的提交：`git log origin/main..HEAD --oneline`（有输出 = 没推，无输出 = 推完了）
- 历史太多时翻页：空格翻页，`q` 退出；简洁视图：`git log --oneline`
- 分支指针：`HEAD -> main` 是本地指针，旁边多了 `origin/main` 才说明远程也同步了

### 7. 每日添加笔记

```powershell
git add notes/day4.md          # 或 git add notes/ 一次加整个目录
git commit -m "添加第4天学习笔记"
git push origin main
```

### 8. GitHub 信息速查

| 项目 | 值 |
| --- | --- |
| 用户名 | `wang041121` |
| 仓库名 | `han` |
| 仓库地址 | https://github.com/wang041121/han |
| 验证远程地址 | `git remote -v`（最权威来源） |
| 换电脑拉取 | `git clone` 仓库地址即可 |

### 9. 对 AI 工具的认知（元认知）

- 大模型单次对话上下文有限，聊久了早期内容会被截断
- 解法：关键知识落到 `notes/` 每日笔记（外部长期记忆），随代码一起版本管理
- 新会话开头先喂背景："我在做 16 周 AI 应用开发计划，第 1 周，项目在 C:\han，已建 venv/Git/GitHub，当前进度……"

## 踩坑记录

- `git rm -r --cached venv` 报 `pathspec did not match`：Git 本来就没追踪这个目录，直接跳过
- `push` 时报 `Connection was reset`：是网络问题不是操作错了，先重试，代码不会丢
- 配了 `.gitignore` 但文件还是被跟踪：因为之前已经 `git add` 过，要先用 `git rm --cached` 解除追踪

