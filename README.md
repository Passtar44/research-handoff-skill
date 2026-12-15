# Research Handoff | 科研交接与终稿陪读

**换对话，不重来。** 用一份项目内的 `研究状态.md` 交接断点和证据。新助手既能接着算，也不会把「继续」当成改稿许可。

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Passtar44/research-handoff-skill/blob/main/demo/research-handoff-colab.ipynb)

[安装](#安装) · [五分钟复现](#五分钟复现) · [验收记录](docs/verification.md) · [视频草稿](docs/video-and-release.md)

## 两套独立 Skill

| Skill | 适用时机 |
| --- | --- |
| [research-handoff](research-handoff/SKILL.md) | 换模型、对话或研究阶段时保存和恢复断点。 |
| [manuscript-readalong](manuscript-readalong/SKILL.md) | 终稿逐句读，核具体写法、数据口径和引文；由作者决定是否改单处。 |

详见 [终稿陪读用法与验收场景](docs/manuscript-readalong.md)。两套可以只装其中一套；陪读技能同样放 .agents/skills/ 目录。

## 安装

本目录外层是演示包。把里面的 **`research-handoff/` 整个目录** 放到你要工作的项目里：

```text
your-project/
├── .agents/skills/research-handoff/
│   ├── SKILL.md
│   └── assets/研究状态模板.md
└── 研究状态.md
```

项目级路径依据 [Codex 官方 Skills 文档](https://developers.openai.com/codex/skills/)和 [Antigravity 官方 Skills 文档](https://antigravity.google/docs/skills/)。Codex 用 `$research-handoff` 显式选择；Antigravity App 用 `/research-handoff`。若某个客户端没有列出技能，先检查项目根目录和版本；也可明确要求助手读取项目里的 `SKILL.md`，但这不能证明该客户端的自动发现正常。未替你启动任一客户端，不声称跨客户端已实测。

## 五分钟复现

**Colab 快速演示：**下载 [research-handoff-colab.ipynb](demo/research-handoff-colab.ipynb)，在 Colab 选择「文件 → 上传笔记本」，再点「全部运行」。默认只展示修改建议；最后一格留空不会改稿。无需 Drive、GPU 或 API Key。也可点上方徽章打开公开 Notebook。

**真实交接测试（终端版）：**

1. 解压包，在包根目录运行以下命令。只第一次创建 `demo-run`，不要覆盖做过的演示结果：

   ```bash
   mkdir demo-run
   cp -R demo/fixture/. demo-run/
   mkdir -p demo-run/.agents/skills
   cp -R research-handoff demo-run/.agents/skills/
   python3 tools/verify.py demo-run before
   ```

2. 把 `demo-run` 作为项目开启全新对话。只告诉助手：「使用 research-handoff，读研究状态，继续核对。」不要给旧聊天或验收答案。它应定位 §3 的第一句，从 CSV 复算并解释与表 1 的差异。
3. 回一句「继续解释」，不要批准修改。用 `python3 tools/verify.py demo-run before` 验证原稿和冻结数据没变。
4. 检查建议无误后，明确批准助手刚才定位的那一处数字，再用 `python3 tools/verify.py demo-run after` 核验。脚本校验整个文件的字节，不只检查数字是否出现。

想演示真实的两端接力：在一个新项目里先让前一端保存状态文件，再在后一端开空白对话接手。上面的样例预置了状态文件，方便把接手续跑与两端应用启动分开验证。执行脚本需 Python 3 标准库，无需模型 API；用聊天客户端复现仍遵循其正常使用额度。

## 范围

这套流程不自动切换模型、不读取额度、不上传研究数据、不传递原聊天，也不能绕开平台的权限设置。公开版本只用虚构材料，发布前请确认署名和许可证。

[独立 Research Checkpoint Flow](https://github.com/Passtar44/research-checkpoint-flow) 提供可直接运行的合成复核示例。[Flowverse 适配](adapters/flowverse/README.md)是实验性草稿，未完成 CLI 端到端验证，也尚未提交上游。
