# <项目名> · 项目说明（AGENTS.md）

本文件只写这个项目自己的事；工作区根 `AGENTS.md` 的公共区规矩仍然优先。

## 一、项目目标

- 做什么：
- 验收标准：

## 二、复用顺序（硬规则）

1. 先查工作区公共库 `python-public/pypub/`，能用就不重复写。
2. 公共库没有，再查本项目 `toolkit/`。
3. 两边都没有，才在本项目 `toolkit/<语言>/<操作>/` 新建。
4. 只有第二个项目也复用时，才把通用部分提升到 `python-public/pypub/`，
   并通过 `norms_py_audit` / `norms_py_register` 登记。

## 三、目录

```
<项目>/
├── AGENTS.md
├── 生成文档/          文档与报告源文件
├── 生成代码/          最终代码
├── 报告.docx          最终报告
├── 图/                任意图片格式（png/jpg/jpeg/webp/gif/bmp/tif/tiff/heic/heif）
└── 工具包/
    ├── python/
    ├── json/
    └── java/
```

## 四、运行与验证

- 运行：
- 测试：
- 已知限制：

## 五、产出要求

- 文档直接沿用原模板的段落与表格样式。
- 代码用标准写法，中文注释简洁。
- 图片放 `图/`，格式不限（png/jpg/jpeg/webp/gif/bmp/tif/tiff/heic/heif），不转码、不改名；中间数据放 `工具包/json/` 或项目约定的位置，不要散落在根目录。
