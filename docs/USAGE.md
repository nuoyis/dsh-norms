# 使用说明（dsh-norms）

## 安装

从 npm：

```text
plugin_manager action=install_bundle target=dsh-norms@1.2.0
```

从本目录开发调试：

```text
plugin_manager action=install_bundle target=<插件目录的绝对路径>
```

安装后新开一个会话生效。改了 `index.js` 或 `lib/` 后，先 `remove_bundle`，再用同一路径 `install_bundle`。

## 第一次使用

1. 插件会在工作区根生成 `AGENTS.md`（插件模板区块）和 `toolkit/`；已有 `AGENTS.md` 会被换成插件模板，原规则搬进 `追加总规则` 区块，原文件备份到 `.norms/backups/`。
2. 需要重新同步时执行 `norms_toolkit action=ensure`（新会话创建时也会自动补）。
3. 建本次会话根文档：`norms_session_root action=ensure name=<会话名>`（同时建 `生成文档/ 生成代码/ 图/ 工具包/`）。
4. 写代码前先 `norms_py_audit` 看公共性，再决定是否 `norms_py_register`。

## 工具

| 工具 | 作用 |
| --- | --- |
| `norms_read` | 按优先级读规则链；可指定路径或会话名。只读 |
| `norms_rule` | 追加一条总规则到 `AGENTS.md`，归一化空白、去重、备份 |
| `norms_status` | 规则数、模块数、公共区、MCP 区、会话目录、根目录散落文件 |
| `norms_py_audit` | 给单个 Python 文件打公共性分并列出扣分行。只读 |
| `norms_py_register` | 审计通过（严格大于 85）才登记；只把路径/分数/时间写进 `更改记录.md` |
| `norms_session_root` | `ensure` / `read` / `append` 本次会话的 `ROOT.md`，`ensure`/`append` 同时建四个内容子目录 |
| `norms_toolkit` | `ensure` 复制插件包 `toolkit/` 到工作区根，并把 `AGENTS.md` 模板区块同步过去（保留用户的追加规则）；`list` 列出当前文件 |

命令：`/rule <文本>` 是 `norms_rule` 的最短入口。

## 配置

| 键 | 默认 | 说明 |
| --- | --- | --- |
| `enabled` | `true` | 总开关 |
| `ruleDirs` | `["python-public"]` | 第二优先级区域；目录或 `.md` 文件 |
| `publicDir` | `python-public` | 公共代码区；登记只允许此目录内文件 |
| `mcpDir` | `python-public/mcp` | MCP 共享文件区，不存凭据 |
| `sessionRootDir` | `session` | 会话根文档目录 |
| `sessionDirs` | `["生成文档","生成代码","图","工具包"]` | 每个会话自动建的内容分桶 |
| `moduleFile` | `更改记录.md` | 模块登记与变更记录 |
| `toolkitDir` | `toolkit` | 项目级工具包目录 |
| `autoToolkit` | `true` | 新 agent 创建时自动补齐缺失的 toolkit 文件 |
| `agentsTemplate` | `assets/AGENTS.md` | 插件包内的 AGENTS.md 模板 |
| `installAgentsTemplate` | `true` | 自动把模板区块写进工作区根 AGENTS.md |
| `threshold` | `85` | 公共性门槛，严格大于 |
| `maxExtraChars` | `4000` | 注入系统提示的额外区域内容预算 |
| `maxRuleChars` | `500` | 单条规则上限 |
| `logKeep` | `20` | “最近写入”保留条数 |
| `injectPrompt` | `true` | 是否注入规则链摘要 |
| `tool` | `true` | 是否注册工具 |
| `command` | `true` | 是否注册 `/rule` |
| `maxScanBytes` | `400000` | 单文件审计上限 |

## 自测

```bash
node tests/test-lib.mjs
node tests/test-apply.mjs
node --check index.js
```

## 发布（npm Trusted Publishing）

发布走 GitHub Actions + npm 官方 [Trusted Publishing](https://docs.npmjs.com/trusted-publishers)：
用 OIDC 换取短时凭据，不需要 `NPM_TOKEN`，也不需要在本机登录 npm。
仓库自带 `.github/workflows/publish.yml`，推送 `v*` tag 或 Actions 手动运行。

### 一次性配置

打开 npm 包设置 `https://www.npmjs.com/package/dsh-norms` → Settings → Trusted publishing，
添加 GitHub Actions：

| 字段 | 值 |
| --- | --- |
| Organization/user | `nuoyis` |
| Repository | `dsh-norms` |
| Workflow filename | `publish.yml` |
| Environment | 留空 |

workflow 文件名、仓库名、Environment 必须完全一致。

### 每次发布

```bash
npm version patch
git push --follow-tags
```

没打 tag 时，也可以到 GitHub Actions 页手动运行 `publish`。

workflow 会校验 npm ≥ 11.5.1、tag 与 `package.json` 版本一致、版本在 npm 上不存在、
`npm pack --dry-run` 通过，然后执行 `npm publish --access public`。

### 发布后

- 仓库加 GitHub topic `dsh-plugin`。
- 市场索引 `market/index.json` 的 `source.commit` 指向本版本源码 commit。
- DSH「插件 → 发现 → 管理索引源」添加：
  `https://raw.githubusercontent.com/nuoyis/dsh-norms/main/market/index.json`
- 可选：向 dsh.so、dsh.works、DSH Plugin Hub 等社区目录提交仓库地址。

完整实现细节见 [DETAIL.md](DETAIL.md)。