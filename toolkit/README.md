# toolkit · 项目级常用工具包

这是 dsh-norms 随插件安装复制到工作区根的**项目级复用区**。它不替代公共库，
只存放「这个项目要用、但还不值得进公共库」的脚本和模板。

## 复用顺序

1. 先查工作区公共库：`python-public/pypub/`
2. 公共库没有，再查本项目：`toolkit/`
3. 两边都没有，才新建脚本，放到 `toolkit/<语言>/<操作>/`
4. 只有第二个项目也复用时，才把通用部分提升到 `python-public/pypub/`

## 目录约定

```
toolkit/
├── README.md            本文件
├── AGENTS.template.md   项目级 AGENTS.md 模板
├── new_project.py       新建项目骨架
├── find_reuse.py        在 pypub 和 toolkit 里找现成函数
├── python/              项目自用 Python 脚本
├── json/                配置、数据样例
└── java/                项目自用 Java 工具
```

## 常用命令

```bash
# 在当前目录建项目骨架（生成文档/生成代码/图/工具包/AGENTS.md）
python toolkit/new_project.py .

# 在指定目录建项目骨架
python toolkit/new_project.py "D:/课程/数据结构作业" --name 数据结构作业

# 找现成函数（先 pypub，后本 toolkit）
python toolkit/find_reuse.py docx
```

`norms_toolkit action=ensure` 会从插件包重新复制缺失的模板文件，已有文件不覆盖。
