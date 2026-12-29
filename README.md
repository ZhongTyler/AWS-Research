# Research

ZhongTyler 的原创内容采用 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE)。第 2 条排除 Anthropic 等指定主体。独立用户为自身目的使用时可自行选择工具。第三方内容保留各自许可，旧版本按随附许可使用。

[2.5.0 · 交付核对与恢复](docs/releases/2.5.0.md)

接续已有研究时，先找出改变判断的证据缺口。交付后可[离线核对报告回执](validation/report-readback.md)，检查版本、覆盖文件和时效。做[系统研究](game-research/system-research/README.md)时，分开验证预设场景和从正常起点连续操作的结果。

## 按任务进入

| 当前需要 | 入口 |
|---|---|
| 开题或恢复研究 | [研究协议](RESEARCH_PROTOCOL.md) |
| 组织多题、接回结果或恢复等待项 | [清单维护](game-research/backlog-maintenance.md) |
| 从空白报告开始 | [报告模板](templates/research-note.md) |



[English](README.en.md)

## 独立使用与相关模块

本仓是 Research 的独立发布内容。按下方业务入口开始，实际环境要求见模块文档与 [module.json](module.json)。AWS 与 meta 可以按需要提供跨模块协作和宿主治理，当前用户授权与已有宿主规则保持权威。

模块相关能力、数据交接和安装审阅见 [协作说明](docs/module-cooperation.md)。只读取本次任务需要的入口，用户项目、账号、资料和工具运行环境按各业务文档放在包外。

```text
python .module/module_manager.py verify
python .module/module_manager.py related
python .module/module_manager.py audit --target <workspace> --modules <related-id>
python .module/module_manager.py fetch --target <workspace> --modules <related-id> --apply
```

先审阅已有同类模块、输入输出和数据归属，再按实际需要执行获取。已有同版本模块通过身份与库存核对后复用，具体业务接线沿协作说明决定。

<!-- module-panorama:start -->
```mermaid
flowchart LR
    game_analysis_decision["GameAnalysisDecision"]
    game_project["GameProject"]
    knowledge["Knowledge"]
    research["Research"]
    skills["Skills"]
    tools["Tools"]
    travel["Travel"]
    research -.-> game_analysis_decision
    research -.-> game_project
    research -.-> knowledge
    research -.-> skills
    research -.-> tools
    research -.-> travel
```

虚线表示可选协作。具体用途与接口见 module.json 和协作说明。 / Dashed edges indicate optional cooperation. See module.json and the cooperation guide.
<!-- module-panorama:end -->

将 Markdown、网址或具体问题转成有来源、有适用边界、能支持下一步的判断。

从 [轻量研究协议](RESEARCH_PROTOCOL.md) 开始；执行入口为 [research-study](.agents/skills/research-study/SKILL.md)，输出可裁剪 [报告模板](templates/research-note.md)。主题报告由使用者在本地维护，本初始包不包含维护者的私人研究材料。

续研或评估流程升级时，先对照已有结论、实现与试验，再说明本轮增量。诊断优先追查真实失败与返修，评审也需核对；区分问题定位与修复效果，按实际证据说明研究深度。文献初筛不代表本地可行性或效果已验证，短研究不强制实验或额外模型。

评估仓库、工具或Skill时，同时考虑原版直接使用、固定原版加薄适配、提炼后实现与暂不采用；理念重叠不代表完整交付无增量。核对正文、配套资源、许可、依赖、调用、维护和恢复成本，分别记录保存、安装、宿主发现、实际调用、项目采用与净收益。安装仍需使用者授权，本包不隐式安装外部Skill。

[深入验证指南](validation/README.md)与[候选模板](templates/validation-candidate.md)将后续试验接入开题、收尾和原复盘窗口。使用者在包外维护自己的清单：按真实缺口、触发条件和owner选题，结果先回原报告再同步状态。安装不携带维护者私人候选，不自动启动试验或新增调度。

本包工具示例以安装包根目录（通常为 `modules/research`）为当前目录；研究报告、采集媒体和队列放使用者指定的包外目录。文档中的维护者历史试跑仅说明已观察范围，不代表接收者已连接或已验收；当前访问、权限和来源覆盖仍须本人核查。

[初始来源目录](sources.json) 包含十一项来源，当前八项正式可选、三项暂停或放弃保留备选；按问题选少量互补来源，跳过停用项。原始文档、论文与源码仍是关键底本。

[游戏设计与拆解](game-research/README.md) 增加十组游戏专门来源、奖项/会议等跨来源筛选维度及视频文字获取路径；有用完整材料可在获得授权后交宿主 Knowledge 自动消化。[每周探索](proactive/README.md) 附带频率、预算和[有用增量/新保留候选简报](proactive/reporting.md)设置模板；安装不自动创建或启用任务。需要使用者在自己的调度器中授权创建，Knowledge 最终精确报告批准规则仍保留。

[MCP 安装和恢复说明](integrations/mcp/README.md) 提供固定依赖、源码/顶层发行包、许可证与配置。账号来源需使用者本人授权，不把维护者凭据带进初始包；普通连接失败时继续文件/网址路径，用户停用的渠道不自动改走网页。

[REA 发行产物研究](integrations/rea/README.md)提供固定 CLI/MCP 接线、可选 `$rea-investigate` skill 和匹配官方参考。需要时明确安装到包外 runtime，再选择注册 MCP/安装 skill；包安装不会自动执行这些动作。完整源码分析仍优先读源码。[工具与证据保存规范](templates/tool-storage.md)区分结论、实验、工具锁、运行依赖、凭据及知识采用，个人内容不随发布或升级迁移。

[游戏开发支持](game-research/development-support.md)说明如何在参考机制调查、开发工具评估与发行版差异排查中按需组合Research、Knowledge、GameAnalysisDecision和REA；Skills包可选提供 `game-decision-support` 入口。缺少模块时沿宿主已有能力继续，不自动补装依赖；证据回项目，体验收益仍需原型与真实Play验证。

[浏览器工具](integrations/browser/README.md)附带SingleFile与Obsidian Web Clipper官方固定版本的准备脚本/哈希；扩展为可选辅助，加载不等于保存链路可用。默认采用原生浏览器读取/字幕/截图与[本地公开网页采集、OCR](integrations/media/README.md)，按[媒体路径](game-research/media-capture.md)保留必要图义和视频时间码。正式游戏消化围绕主题优先3–4篇、最多6篇，不足不凑数。包内不含维护者页面快照、媒体、浏览器profile或354MB本机运行时。

目录附带与工具接通是两回事。安装资料仍需联网取得依赖和连接远程服务，不是完整离线镜像。本包通过 AgentWorkSpace 按需安装到 modules/research；正式版本、来源提交和文件清单见发行说明、catalog 与 _release.json。安装不创建周期任务、连接账号或授予自动入库权限。研究报告与采集材料放在使用者指定的包外目录，升级和回滚不会接管它们。

## 可选通用 Tools

独立 Tools 包集中维护三模型决策网关、REA、媒体和来源工具。Research 保留问题、材料、实测与采用依据；Knowledge 保留知识，项目保留决定。新配置优先使用 Tools 包外版本化 home；本包既有 integrations helper 保留兼容，不迁移历史试验，不自动重写现有 MCP 路径。缺少 Tools 时原 Markdown/网址/Agent 研究路径继续可用。

每轮可按需运行工具轻量检查；只在代码/依赖变更时做相关回归、握手与小输入，效果复盘记录使用、纠正、回退、耗时和 unknown 成本。新调用方必须验证业务适配和原路径回退；登记不等于接入，连接不等于收益。包安装不自动下载模型或开启调度。

[模型自主选择与复盘模板](templates/decision-model-policy.md)补齐手动研究和周期研究的使用约定。接收者一次明确授权后，Agent可自行选择调用/跳过及已配置backend；保留原路径和全部材料，通常一个主模型，必要时有界对照。记录实际消费、纠正/漏项、失败回退、端到端时间和成本，未知不回填0；既有两路线各四次合并窗口逐模型/profile复盘，依证据调整已验证用途和优先级。严重退化及时回退；调度变化、安装升级、许可和新流程按原门。Tools为可选能力，缺失时直接研究不受阻，安装本包不继承维护者的授权或连接状态。

## 可选源码参考

[固定版本游戏源码参考库](reference-library/README.md)提供8项推荐、18组备选、固定提交/哈希/许可与包外恢复入口。日常MD/网址、游戏研究和开发支持按问题选1–2项实际读取；安装不下载源码、启动游戏、启用调度或授权Knowledge消化。


单游戏档案按[深度拆解流程](game-research/deep-game-analysis/README.md)执行：全域盘点、条件返回与本批/整作状态分开；研究产物供直接查阅，不参与Ingest或待消化登记。交付前反查原目标、重要遗漏、事实与证据深度；可选evidence-audit、source-fidelity与human-research-expression，缺少时按正文就地检查并说明，不自动安装。工程验证不替代研究充分性或读者理解。

本版研究方法更新至v1.5，包含同稿制作、阶段控制与包内研究表达渲染器。真实资料、报告及关联目录由接收方在包外维护；安装不启动研究、采集、模型、调度或其他会话。

## 单文件交付检查

图解报告的构建入口增加依赖摘要。已有 HTML 可运行 `python .agents/skills/human-research-expression/scripts/audit_html_dependencies.py <report.html> --output <audit.json> --check-runtime`。运行资源、来源链接及内嵌附件的后续依赖按 [交付合同](.agents/skills/human-research-expression/references/sharing-and-dependencies.md) 核对。事件与关系表达按真实阅读问题选择。

## 2.2.0：持续试玩与编辑回执

[系统研究](game-research/system-research/README.md)可从 Markdown 主本和 reader.json 生成同源 HTML，复用目录与领域导航，在模态浮层中保留原型状态、阅读位置与焦点。此分支需要 lxml、PowerShell 7；基础 Markdown 研究不需要这些附加依赖。包中不附真实游戏案例或素材。

[可选编辑适配](game-research/deep-game-analysis/report-polish.md)绑定当前全文、导航短标题、图文位置和表达元数据，分别保留真实工具调用、整页理解、逐项保真、页面及采用依据。copy-polish 执行器和在线模型服务不在包内，只有已配置且授权时才调用；未配置时继续人工编辑与基础表达。

[升级与恢复](upgrades/2.2.0.md) · [范围、来源与验证](docs/2.2.0-review.md)。独立版本从2.1.0升级至2.2.0，原输入格式和既有研究入口保留。
