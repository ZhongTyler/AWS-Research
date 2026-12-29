# Research

Original work by ZhongTyler is licensed under [MIT + NO CLAUDE (MITNC-1.0)](LICENSE). Section 2 excludes Anthropic and other defined parties. Independent users may choose their tools for their own non-Anthropic purposes. Third-party material and earlier versions retain their respective terms.

[2.5.0 · Release and recovery](docs/releases/2.5.0.md)

Resume a question from gaps in its existing evidence. [Check saved report receipts offline](validation/report-readback.md) for version, file coverage and freshness. For [system studies](game-research/system-research/README.md), distinguish a prepared scene from progress reachable through normal play.

## Task entry points

Start or resume with the [research protocol](RESEARCH_PROTOCOL.md). Organize multiple questions and asynchronous receipts through [backlog maintenance](game-research/backlog-maintenance.md); recipient-owned queues stay outside this package. Use the [report template](templates/research-note.md) only when a file is needed.


[简体中文](README.md)

Collect sources and compile traceable studies and reader navigation.

This repository is the independent publication authority for Research. Start with the [domain guide](README.md) and the [module contract](module.json). Follow the listed runtime prerequisites. User projects, facts, accounts and runtime stay in user-owned locations. AWS and meta are optional collaboration and governance integrations.

```text
python .module/module_manager.py verify
python .module/module_manager.py related
python .module/module_manager.py audit --target <workspace> --modules <related-id>
python .module/module_manager.py fetch --target <workspace> --modules <related-id> --apply
```

Review existing workflows, ownership and interfaces before retrieval. The manager reuses a matching verified module and preserves existing directories and edits. Fetching a peer does not run its services or complete a business integration. See [cooperation](docs/module-cooperation.md) for handoff and recovery.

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

The [AWS overview](https://github.com/ZhongTyler/AgentWorkSpace) presents the full module network. This module retains original third-party notices and the reviewed 1.30.0 source record. Independent module versioning starts at 2.0.0.

## 2.1.0 additions

Report renderers include dependency summaries. Use `.agents/skills/human-research-expression/scripts/audit_html_dependencies.py` to inspect existing HTML runtime resources, source links and embedded-attachment references. Expression selection covers event, relationship and mechanism questions. This release uses committed method snapshots.

## 2.2.0: persistent prototypes and editorial receipts

The [system-study route](game-research/system-research/README.md) projects Markdown and reader.json into HTML using the existing contents/domain navigation. Its modal keeps the prototype iframe alive across close/reopen, restores reader position and focus, and coordinates Escape handling. This optional branch requires lxml and PowerShell 7; basic Markdown research remains available without them. No real studies or game assets ship with this package.

The [offline editorial adapter](game-research/deep-game-analysis/report-polish.md) binds the current draft, short navigation titles, visual positions and retained expression metadata. It distinguishes actual service execution, whole-report review, individual fidelity decisions, page checks and adoption. A compatible local copy-polish executor must be explicitly configured; online service and data/cost authorization are separate. Without that configuration, continue manual editing and basic expression.

See [upgrade/recovery](upgrades/2.2.0.md) and [scope/source/validation](docs/2.2.0-review.md). Existing inputs and research entrypoints remain supported.
