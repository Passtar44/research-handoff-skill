# Humanize / Flowverse 只读适配草稿

`research_checkpoint/` 为独立 Flow 的目录模板，`verse/research_checkpoint/hmz.toml` 为待公开仓库建好之后提交的索引模板。两个文件中的 OWNER 是占位符。这个样例只读随包的虚构断点、CSV 和论文，输出拟改建议。没有外部工作区入口、模型角色或网络调用。

在本目录运行：
```sh
python3 -I -B research_checkpoint/__init__.py
python3 -I -B check.py
```

验收：Python 本地示例和模拟入口测试通过；也用 Python 3.13.5、hmz 0.4.0 的真实装饰器验证了导入与固定样例的计算结果。实际 `hmz exec` 在此云端环境遇到无法启动守护进程的权限限制，未完成 CLI 端到端验收。没有登录或启动任何模型工具。

发布前：用实际仓库 URL 替换 OWNER，先在可运行 hmz 守护进程的隔离环境下跑 `hmz exec -f ./research_checkpoint -p budget.duration=30s demo`（不传模型角色），留存完整输出。取得许可后再打 Git 标签和提交索引；不要放真实稿件。参考 [官方 Flow 文档](https://humanfia.ai/humanize/builder/flow) 和 [Flowverse 贡献规范](https://github.com/humanfia/flowverse/blob/main/CONTRIBUTING.md)。
