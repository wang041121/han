\# Git 推送过程中的常见错误整理



> 整理自实际开发过程中遇到的真实报错，按「现象 - 原因 - 解决」三段式记录。

> 涉及仓库：han（Python 学习项目，GitHub）



\---



\## 错误一：Connection was reset（连接被重置）



\*\*报错现象\*\*



```text

fatal: unable to access 'https://github.com/.../':

Recv failure: Connection was reset

```



\*\*根本原因\*\*



国内网络访问 GitHub 不稳定，连接在中途被重置。这是环境问题，不是操作错误。



\*\*解决方法（按顺序排查）\*\*



1\. 直接重试 `git push origin main`，抽风是间歇性的，经常第二次就成功

2\. 浏览器打开 GitHub 测试网络是否可达

3\. 如果用了代理，配置 Git 走代理：

&#x20;  `git config --global http.proxy http://127.0.0.1:7890`

4\. 换时段推送（避开网络高峰期）



\*\*关键认知\*\*



commit 在本地，push 失败代码不丢。本地提交已经安全存档，等网络恢复再推即可。



\---



\## 错误二：pathspec 'venv/' did not match any files



\*\*报错现象\*\*



```text

fatal: pathspec 'venv/' did not match any files

```



\*\*出现场景\*\*



执行 `git rm -r --cached venv` 想解除对虚拟环境的追踪时报错。



\*\*根本原因\*\*



Git 本来就没有追踪过 venv 目录，所以没有东西可以解除追踪。



\*\*解决方法\*\*



报错即可跳过删除步骤，直接补写忽略规则即可：



```powershell

"venv/" | Add-Content .gitignore

git add .gitignore

git commit -m "配置 .gitignore 忽略虚拟环境"

```



\---



\## 错误三：误把 venv 上传到了 GitHub



\*\*问题现象\*\*



`.gitignore` 里写了 `venv/`，但虚拟环境还是被推到了远程仓库。



\*\*根本原因\*\*



`.gitignore` 只对「未被追踪」的文件生效。venv 在写忽略规则之前就已经被 `git add` 并 commit 过了，属于已追踪文件，忽略规则对它无效。



\*\*解决方法\*\*



先解除追踪，再让忽略规则生效：



```powershell

git rm -r --cached venv        # 解除 Git 追踪，本地文件保留

git add .gitignore             # 确保 .gitignore 里有 venv/

git commit -m "移除误传的venv文件夹"

git push origin main

```



\*\*关键认知\*\*



已经提交过的文件想从远程移除，必须先 `git rm --cached`，光改 `.gitignore` 没用。



\---



\## 错误四：commit 之后忘记 push



\*\*提示信息\*\*



```text

Your branch is ahead of 'origin/main' by 2 commits.

&#x20; (use "git push" to publish your local commits)

```



\*\*根本原因\*\*



commit 只是本地存档，push 才是同步云端，两者是独立步骤。提交了但没推送，GitHub 上就看不到。



\*\*判断方法\*\*



\- `git status` 出现 `ahead of 'origin/main' by N commits` = 有 N 次提交没推

\- `git log origin/main..HEAD --oneline` = 列出所有未推送的提交

\- `git log` 里分支标记只有 `(HEAD -> main)` 没有 `origin/main` = 没推



\*\*解决方法\*\*



```powershell

git push origin main

```



推完用 `git status` 确认显示 `Your branch is up to date with 'origin/main'`。



\---



\## 错误五：新文件处于 Untracked 状态没被提交



\*\*提示信息\*\*



```text

Untracked files:

&#x20;       day1.md

&#x20;       day3.md

```



\*\*根本原因\*\*



新建的文件 Git 看见了但还没开始记录，commit 时不会包含它们。



\*\*解决方法\*\*



```powershell

git add day1.md day3.md     # 或 git add notes/ 一次加整个目录

git commit -m "添加学习笔记"

git push origin main

```



\---



\## 错误六：网页端改了文件，本地推送被拒



\*\*报错现象\*\*



在 GitHub 网页上直接编辑了文件后，本地再 push 时提示冲突或被拒绝（提示需要 fetch first / non-fast-forward）。



\*\*根本原因\*\*



网页上的修改产生了新的远程提交，本地仓库不知道，两边历史分叉了。



\*\*解决方法\*\*



本地推送前先拉取远程更新：



```powershell

git pull origin main

git push origin main

```



\*\*关键认知\*\*



网页改完记得下次本地开发前先 `git pull`，把远程改动同步回来，避免冲突。



\---



\## 附：标准工作流（避免以上错误）



```powershell

git status          # 1. 先看状态

git add -A          # 2. 暂存全部变动

git commit -m "说明" # 3. 本地存档

git push origin main # 4. 同步云端

git status          # 5. 确认 up to date

```



\## 附：三条最重要的坑位认知



1\. commit 是本地存档，push 是上传，两件事分开做

2\. .gitignore 只挡「没追踪过」的文件，已提交的要先 git rm --cached

3\. push 失败（网络问题）代码不丢，因为 commit 已经安全存在本地



