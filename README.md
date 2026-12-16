# 科研交接与终稿陪读

昨天读到第 3 节，发现正文写着 9.67 lx，表 1 却是 8.00 lx。今天换了个对话，怎么让它直接从这两个数查起？

我把进度写进项目里的 [研究状态.md](demo/fixture/研究状态.md)。写清楚方法已经定了、表里两组样本数已经查过，下一步打开哪份 CSV、核对哪一句。新对话里只要说：

> 用 research-handoff 读研究状态，接着核对。

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Passtar44/research-handoff-skill/blob/main/demo/research-handoff-colab.ipynb)

## 先试一遍

打开上面的 [Notebook](demo/research-handoff-colab.ipynb)，点「全部运行」。它会在临时目录生成一份模拟短稿和六行数据，算出两个平均值，把建议改的那一行标出来。最后一格留空就停在建议这一步。想看改动前后的差异，照第 4 步填入确认语，单独再跑一次那格。

## 两个 Skill，按需安装

把要用的文件夹整个复制到自己项目的 `.agents/skills/` 下。

| 什么时候用 | 复制哪个文件夹 | 可以这样说 |
| --- | --- | --- |
| 准备换对话 | [research-handoff](research-handoff/) | 把今天定下来的方法、查过的数据和下一步写进研究状态。 |
| 从头读终稿 | [manuscript-readalong](manuscript-readalong/) | 小节末尾一定要预告下一节吗？帮我查查期刊有没有这条要求。 |

在 [Codex](https://developers.openai.com/codex/skills/) 里用 `$research-handoff`，在 [Antigravity](https://antigravity.google/docs/skills/) 里用 `/research-handoff`。也可以直接让助手读对应目录里的 `SKILL.md`。

交接时保存进度，陪读时逐句讨论。说「继续」就接着查；决定要改了，再指明同意哪一处。[看三个陪读例子](docs/manuscript-readalong.md)

## 换个空白对话试试

从仓库根目录运行下面的命令，准备一个独立的练习项目。已用过 `demo-run` 的话，先给新目录换个名字。

```bash
mkdir demo-run &&
cp -R demo/fixture/. demo-run/ &&
mkdir -p demo-run/.agents/skills &&
cp -R research-handoff demo-run/.agents/skills/ &&
python3 tools/verify.py demo-run before
```

1. 在新对话中打开 `demo-run` 项目，只发开头那句「接着核对」。看它能否从 CSV 算出两个数，解释差异，再指出具体要改哪一句。
2. 追问「为什么 B 组样本多，会影响结果？」回到仓库根目录，运行 `python3 tools/verify.py demo-run before`。这时三份文件都应和最初一样。
3. 看完建议后，明确同意只改第 3 节首句的数字。改完运行 `python3 tools/verify.py demo-run after`。脚本会比对整份短稿、CSV 和研究状态，连额外改掉一个标点也能查到。

[核对答案](docs/verification.md) · [视频脚本](docs/video-and-release.md) · [独立 Python 示例](https://github.com/Passtar44/research-checkpoint-flow) · [Flowverse 适配](adapters/flowverse/README.md)
