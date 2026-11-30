<!-- norms:template:begin -->
# 工作区约定

本文件由 dsh-norms 提供；模板区块随插件升级更新，`追加总规则` 区块里是用户补充，二者互不覆盖。

## 规则顺序

1. 本文件
2. 项目 `AGENTS.md`
3. 项目 `toolkit/README.md`
4. `session/<会话名>/ROOT.md`

项目规则更具体，优先执行；但不得违反本文件的硬规则。

## 目录

```text
<工作区>/
├── AGENTS.md
├── 更改记录.md
├── python-public/       公共 Python；pypub 可直接 import；mcp/ 不放凭据
├── toolkit/             项目工具包，插件自动复制
└── session/
    └── <会话名>/
        ├── 生成文档/     文档与报告源文件
        ├── 生成代码/     最终代码
        ├── 图/           任意图片格式（png/jpg/jpeg/webp/gif/bmp/tif/tiff/heic/heif）
        ├── 报告.docx
        └── 工具包/<语言>/<操作>/   中间脚本
```

工作区外项目按同样结构：`生成文档/`、`生成代码/`、`图/`（任意图片格式）、`报告.docx`、`工具包/<语言>/<操作>/`。

## 硬规则

- 公共 Python 公共性必须 **>85** 才能登记；只登记 `python-public/` 下的模块，`__init__.py` 不登记。
- 根 `AGENTS.md` 只写公共区规矩、项目级引导与核心规则；时间、变更与模块登记只写 `更改记录.md`。
- 代码类项目先查 `python-public/pypub`，再查项目 `toolkit`，都没有才在 `toolkit/<语言>/<操作>/` 新建；第二个项目复用才提升到 `pypub`。
- 运行时目录 `python-public/`、`toolkit/`、`session/` 不改名、不移动；根目录只允许 `AGENTS.md`、`更改记录.md`、这三个目录和 `.norms/`、`.dsh-*`。
- 会话产出放 `session/<会话名>/`；最终代码进 `生成代码/`，图片进 `图/`（格式不限，不转码不改名），脚本与中间产物进 `工具包/<语言>/<操作>/`。
- 用户强调的总规则用 `norms_rule` 或 `/rule` 写进本文件末尾的 `追加总规则` 区块。
- 本机没有 matplotlib/LibreOffice；画图用 `pypub.canvas`，PDF 用 `pypub.pdftext`，Office 转换用 `pypub.officecom`。
- 发布走 GitHub Actions + npm Trusted Publishing（`.github/workflows/publish.yml`，推 `v*` tag）；不存 NPM_TOKEN，不手工 `npm publish`。
<!-- norms:template:end -->

## 追加总规则（norms 维护）

<!-- norms:rules:start -->
<!-- norms:rules:end -->