# agent-md-initializer

基于仓库事实初始化代码系统的 Agent 指令。

`agent-md-initializer` 帮助编码 Agent 从可观察的代码仓库事实出发，创建、审计并安全更新 `AGENTS.md`。它采用第一性原理思考，避免堆砌通用模板或未经验证的规则。

## 功能

- 定位仓库边界，并识别目录层级中的现有指令文件。
- 从项目清单、脚本、CI 工作流、测试和源码布局建立证据地图。
- 明确区分事实、团队惯例和待验证假设。
- 支持初始化、审计和最小化更新三种模式。
- 生成包含命令与质量门禁的简洁、可执行指南。
- 保留已有指令，避免修改无关的源代码。

## 使用方式

在代码仓库中调用 skill：

```text
使用 $agent-md-initializer 为当前仓库初始化或审计 AGENTS.md。
```

查看确定性的仓库盘点结果：

```bash
python scripts/inspect_repo.py --path .
```

## 输出约定

生成的根目录指南通常包括：

1. 仓库范围与系统目的
2. 系统地图与外部边界
3. 工作约定和生成文件边界
4. 已验证的安装、格式化、测试和构建命令
5. 变更与安全规则
6. 完成检查清单
7. 假设与开放问题

命令和架构必须能够从仓库中验证。无法确认的内容必须标记为未知，不得自行编造。

## 仓库结构

- `SKILL.md`：skill 入口和运行契约
- `references/first-principles.md`：第一性原理分析参考
- `references/agent-md-template.md`：输出结构和字段规范
- `scripts/inspect_repo.py`：无第三方依赖的仓库盘点脚本
- `agents/openai.yaml`：界面元数据和调用策略

## 校验

修改 skill 后运行 Codex skill 校验器：

```bash
python quick_validate.py path/to/agent-md-initializer
```

仓库盘点脚本要求 Python 3.8 或更高版本，不依赖第三方库。
