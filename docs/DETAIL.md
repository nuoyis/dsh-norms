# 工作区规范化（dsh-norms）

> 作者：nuoyis/dsh-norms · 许可证：MIT
>
> 安装、工具、配置与发布见 [USAGE.md](USAGE.md)。

这个插件解决五件事：

1. 每次装配系统提示时，先给出**规则链**：工作区 `AGENTS.md` 第一，用户指定目录区域第二，公共区第三，本次会话根文档第四。
2. 用户重点强调、要求长期生效的**总规则**，直接写进根 `AGENTS.md` 的托管区块，不靠对话记忆。
3. 每个会话在 `session/<会话名>/ROOT.md` 有独立根文档，记目标、决定和进展。
4. 插件自带 `toolkit/`，随安装/首次运行复制到工作区根，给项目级脚本一个先于公共库扩展的落点。
5. 公共 Python 先做**公共性审计**，严格大于阈值（默认 85）才允许登记；登记只把路径、分数、时间记入 `更改记录.md`，不复制 API/参数。

## 规则链

| 优先级 | 来源 | 说明 |
| --- | --- | --- |
| 1 | `<工作区>/AGENTS.md` | 最高优先级；DSH 本身已把它作为持久用户消息注入 |
| 2 | `Config.ruleDirs` | 每项可以是目录（读其中 `AGENTS.md`）或 `.md` 文件；默认 `python-public` |
| 3 | `<publicDir>/` | 公共 Python 模块与 `mcp/` 共享文件；读 `README.md` |
| 4 | `<sessionRootDir>/<会话名>/ROOT.md` | 本次会话的根文档，由 `norms_session_root` 维护；同时补齐 `生成文档/ 生成代码/ 图/ 工具包/` |

注入的 section 名为 `norms:index`，`order: 950`，位于文件引用（900）之后、Bash 工具说明（1000）之前。文件读失败时只降级成一行提示，不影响装配。

## 工具

| 工具 | 作用 |
| --- | --- |
| `norms_read` | 按优先级读规则链；可指定单个路径或会话名。只读 |
| `norms_rule` | 把一条总规则追加到根 `AGENTS.md`，归一化空白、去重、备份 |
| `norms_status` | AGENTS 规则数、更改记录模块数、公共区与 MCP 目录、会话根目录、根目录散落文件、未登记模块 |
| `norms_py_audit` | 给单个 Python 文件打公共性分并列出扣分行。只读 |
| `norms_py_register` | 审计通过（严格大于阈值）才登记；只把路径/分数/时间写进 `更改记录.md` |
| `norms_session_root` | `ensure` / `read` / `append` 本次会话的 `ROOT.md`，`ensure`/`append` 同时补齐四个内容子目录 |
| `norms_toolkit` | `ensure` 复制插件包 `toolkit/` 到工作区根，并把 `AGENTS.md` 模板区块同步过去（保留用户的追加规则）；`list` 列出当前文件 |

命令：`/rule <文本>` 是 `norms_rule` 的最短入口。

## 托管区块

AGENTS.md 只保留规则区块，模块登记与最近写入放在 `更改记录.md`；两处都按 marker 原位更新，区块外内容一个字不动：

```md
## 追加总规则（norms 维护）
<!-- norms:rules:start -->
- 用户强调的总规则正文
<!-- norms:rules:end -->

## 公共 Python 模块索引（norms 维护）  ← 在 更改记录.md
<!-- norms:modules:start -->
### `python-public/pypub/docx.py` · 公共性 99.4
- 登记：2026-11-27 19:11
<!-- norms:modules:end -->
```

- 区块不存在时追加到文件末尾；已存在时原位更新。
- 每次写入前把原文件复制到 `<工作区>/.norms/backups/`，保留最近 20 份。
- 写入走临时文件 + rename，避免半截文件。
- 规则去重按“归一化空白后的正文”判断；模块按路径原位更新，不重复堆条目。

## 公共性评分

满分 100，阈值默认 85，**严格大于**才通过：

| 分项 | 权重 | 规则 |
| --- | --- | --- |
| api | 0.30 | 有公开 `def`/`class` 或公开全大写常量即 100 |
| doc | 0.25 | 公开函数/类有 docstring 的比例 |
| portability | 0.25 | 绝对路径、用户目录、工作区字面量每处扣 12；`if __name__` 扣 10 |
| param | 0.10 | 公开函数带非 `self` 参数的比例 |
| sideEffect | 0.10 | 顶层副作用语句每条扣 15 |

这是文本启发式，不执行代码、不做类型推断；它衡量“能不能被第二个项目直接拿去用”，不衡量代码对不对。阈值可在 `threshold` 调，但调低只影响登记门槛，不改变评分。

## 配置

| 键 | 默认 | 说明 |
| --- | --- | --- |
| `enabled` | `true` | 总开关 |
| `ruleDirs` | `["python-public"]` | 第二优先级区域；目录或 `.md` 文件，相对工作区或绝对路径 |
| `publicDir` | `python-public` | 公共代码区；登记只允许此目录内的文件 |
| `mcpDir` | `python-public/mcp` | MCP 共享文件区（只建目录提示，不存凭据） |
| `sessionRootDir` | `session` | 会话根文档目录 |
| `sessionDirs` | `["生成文档","生成代码","图","工具包"]` | 每个会话自动建的内容分桶 |
| `moduleFile` | `更改记录.md` | 模块登记与变更记录；AGENTS.md 不再放模块索引 |
| `toolkitDir` | `toolkit` | 项目级工具包目录（相对工作区） |
| `agentsTemplate` | `assets/AGENTS.md` | 插件包内的 AGENTS.md 模板 |
| `installAgentsTemplate` | `true` | 自动把模板区块写入工作区根 AGENTS.md，规则区块保留 |
| `autoToolkit` | `true` | 插件加载时自动复制缺失的 toolkit 文件 |
| `threshold` | `85` | 公共性门槛，严格大于 |
| `maxExtraChars` | `4000` | 注入系统提示的额外区域内容预算 |
| `maxRuleChars` | `500` | 单条规则上限 |
| `logKeep` | `20` | “最近写入”保留条数 |
| `injectPrompt` | `true` | 是否注入规则链摘要 |
| `tool` | `true` | 是否注册工具 |
| `command` | `true` | 是否注册 `/rule` |
| `maxScanBytes` | `400000` | 单文件审计上限 |

## 安装

见 [USAGE.md](USAGE.md#安装)。安装后确认 bundle 的 application 状态为 applied，再用 `cordis_inspect_query` 看 `norms` 行和七个工具是否挂上。

## 边界

- 不把 MCP 凭据、token 写进工作区；`mcpDir` 只放共享文件。
- 不扫描 `python-public/archive/` 的大量项目副本；只统计 `pypub/` 与 `mcp/` 下的 `.py`。
- `norms_py_register` 拒绝 `__init__.py`，请登记它引用的具体模块。
- 根目录散落文件只在 `norms_status` 报告，不自动搬动；归置仍用 `python-public/tools/organize_by_session.py`。