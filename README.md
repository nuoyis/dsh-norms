# 工作区规范化（dsh-norms）

> 作者：nuoyis/dsh-norms · 许可证：MIT

把「用户重点强调的总规则」沉淀到工作区根 `AGENTS.md`；模块登记只写 `更改记录.md`，不写 API/参数。
并让每次模型的系统提示先看到规则链。

- 规则链：根 `AGENTS.md` → 指定目录区域 → 公共区 `README.md` → 本次会话 `ROOT.md`
- 强调规则：`norms_rule` 或 `/rule <文本>` 直接写进 `AGENTS.md` 托管区块
- 会话根文档：`session/<会话名>/ROOT.md`
- 项目工具包：插件自带 `toolkit/`，安装/首次运行复制到工作区根；`norms_toolkit` 可补复制
- 公共 Python：`norms_py_audit` 评分，严格大于 85 才允许 `norms_py_register`；只把路径、分数、时间记入 `更改记录.md`

## 安装

从 npm：

```text
plugin_manager action=install_bundle target=dsh-norms@1.1.1
```

从本目录（开发时）：

```text
plugin_manager action=install_bundle target=<插件目录的绝对路径>
```

安装后新开一个会话生效；源码改动后要 `remove_bundle` 再 `install_bundle`。

## 目录

```text
dsh-norms/
├── index.js            Host 入口：prompt section、7 个工具、/rule 命令
├── lib/pyaudit.js      Python 公共性评分
├── lib/agentsmd.js     AGENTS.md 规则区块、更改记录模块区块、备份、原子写
├── toolkit/            随包复制的项目级工具包（README/模板/脚手架/查找）
├── tests/              本地自测
├── market/index.example.json   插件市场索引模板（format 1）
├── package.json
├── cordis.patch.yml
├── locale/{en,zh}.json
├── icon.svg
├── docs/DETAIL.md      完整说明
├── LICENSE
└── README.md
```

## 自测

```bash
node tests/test-lib.mjs
node tests/test-apply.mjs
node --check index.js
```

## 发布（npm Trusted Publishing）

发布走 GitHub Actions + npm 官方的 [Trusted Publishing](https://docs.npmjs.com/trusted-publishers)：
用 OIDC 换取短时凭据，**不需要 `NPM_TOKEN`**，也不需要在本机登录 npm。
仓库里已带 `.github/workflows/publish.yml`，只在推送 `v*` tag 时执行。

### 一次性配置

1. 打开 npm 包设置：`https://www.npmjs.com/package/dsh-norms` → Settings →
   Trusted publishing → 添加 GitHub Actions：

   | 字段 | 值 |
   | --- | --- |
   | Organization/user | `nuoyis` |
   | Repository | `dsh-norms` |
   | Workflow filename | `publish.yml` |
   | Environment | 留空 |

   workflow 文件名、仓库名、Environment 必须与这里完全一致，否则 npm 会拒绝。

2. 确认仓库的 Actions 允许运行（公开仓库默认允许）。

### 每次发布

```bash
npm version patch   # 或 minor / major，改 package.json 版本并打 vX.Y.Z tag
git push --follow-tags
```

也可以到 GitHub 的 Actions 页手动运行 `publish`（workflow_dispatch），
适合没打 tag 时先发一版；手动运行时只校验版本不在 npm 上。

tag 推送后 workflow 会先校验：npm ≥ 11.5.1、tag 与 `package.json` 版本一致、
该版本在 npm 上不存在、`npm pack --dry-run` 通过；然后执行
`npm publish --access public`。Trusted Publishing 会自动附带 provenance，
发布成功后可在 npm 包页看到 “Built and signed on GitHub Actions”。

### 发布后

- GitHub 仓库加 topic `dsh-plugin`（社区目录与自动扫描靠这个 topic 发现插件）。
- 插件市场索引保持 `market/index.json`，`source.commit` 指向本版本源码 commit；
  DSH 的 Discover 支持添加一个 http(s) JSON 索引地址：

  ```text
  https://raw.githubusercontent.com/nuoyis/dsh-norms/main/market/index.json
  ```

  在 DSH「插件 → 发现 → 管理索引源」添加该地址，即可搜索并安装。
  索引必须是最终地址（DSH 拒绝重定向），版本带 `engines.dsh`。
- 可选：向 dsh.so、dsh.works、DSH Plugin Hub 等社区目录提交仓库地址；
  它们多数按 GitHub 的 `dsh-plugin` topic 自动收录，少数需要在其提交页登记。

完整功能、配置与评分规则见 [docs/DETAIL.md](docs/DETAIL.md)。