# Day 5：Git —— 给作品集一个"家"

> 目标：把 `learn/stage0` 变成一个 Git 仓库，完成 3 次提交，并推到远程仓库。
> 过关标准：**改坏一个文件后，能用一条命令退回上一个版本；远程仓库里能看到你的笔记。**

## 一、为什么测试要会 Git

- 所有公司的测试用例、缺陷报告、自动化脚本，都在 Git 里
- **改坏了能退回去**：这是最实用的功能，比"备份一份"可靠一万倍
- 你的作品集放上去，面试直接给链接
- 简历写"熟悉 Git 基本操作"，是加分项里的隐形门槛

## 二、先理解一个模型：三个区

```
工作区（你正在编辑的文件）
   ↓ git add          ← 挑这次要提交的改动
暂存区（准备提交的清单）
   ↓ git commit       ← 打包成一个版本，写说明
本地仓库（历史版本）
   ↓ git push         ← 传到云端
远程仓库（Gitee / GitHub）
```

**记住一句话：add 是"选"，commit 是"拍快照"，push 是"上传"。**

## 三、六个命令，今天只用这些

| 命令 | 作用 |
|---|---|
| `git init` | 把当前文件夹变成仓库 |
| `git status` | 看现在有什么改动（**用得最多**） |
| `git add .` | 把所有改动放进暂存区 |
| `git commit -m "说明"` | 提交一个版本 |
| `git log` | 看历史版本 |
| `git push` | 推到远程 |

## 四、操作步骤

### 第 1 步：安装 Git

任选一条路：

**路线 A（一条命令）**：打开 PowerShell，粘贴：

```
winget install --id Git.Git -e
```

装完**关掉所有终端窗口再重开**，输入 `git --version` 验证。

**路线 B（安装包）**：访问 `https://git-scm.com/download/win` 下载，一路"下一步"默认安装。

### 第 2 步：配置身份（只需一次）

```
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

### 第 3 步：把学习目录变成仓库

在文件资源管理器进入 `learn\stage0`，地址栏输入 `powershell` 回车，然后：

```
git init
git status
```

### 第 4 步：交三次作业（三次 commit）

```
git add .
git commit -m "docs: 新增阶段0学习计划与术语本"

git add .
git commit -m "docs: 新增接口拆解笔记"

git add .
git commit -m "feat: 新增Excel核对练习与结果"

git log --oneline
```

### 第 5 步：建远程仓库

**Gitee（国内快，推荐先用）**：gitee.com 注册 → 新建仓库 → 名字 `game-qa-portfolio` → **不要**勾选初始化 README。

**GitHub**：github.com 注册 → New repository → 同样不要初始化。

### 第 6 步：推到远程

```
git remote add origin 你的仓库地址
git branch -M main
git push -u origin main
```

按提示输入账号密码（GitHub 需要用 Personal Access Token 代替密码，Gitee 可直接用密码）。

## 五、卡点预案

| 卡在哪 | 怎么办 |
|---|---|
| `git` 不是内部命令 | 没装好，或装完没重开终端 |
| 要输密码但不知道输什么 | Gitee 用登录密码；GitHub 去 Settings → Developer settings → Token 生成一个 |
| push 报 `rejected` | 远程仓库里有文件（初始化时勾了 README），先 `git pull --rebase origin main` |
| 中文文件名乱码 | `git config --global core.quotepath false` |
| 网络连不上 GitHub | 换 Gitee，或稍后重试 |

## 六、自检清单

- [ ] `git --version` 有输出
- [ ] `git log --oneline` 能看到 3 条提交
- [ ] 远程仓库网页上能打开你的笔记
- [ ] 故意改坏一个文件，用 `git checkout -- 文件名` 能还原
