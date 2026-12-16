# 用 Humanize 复核样例短稿

想直接看运行结果，可以用[独立仓库](https://github.com/Passtar44/research-checkpoint-flow)。这里保留了 Flow 和索引的目录结构，方便对照两份配置。

- [Flow 配置](research_checkpoint/hmz.toml) 指向 [Python 入口](research_checkpoint/__init__.py)。
- [索引模板](verse/research_checkpoint/hmz.toml) 用同一个 URL 引用这个 Flow。两份模板中的 `OWNER` 都是占位符。

## 本地运行

在 `adapters/flowverse/` 目录里用 Python 3.11 或更高版本运行：

```sh
python3 -I -B research_checkpoint/__init__.py
python3 -I -B check.py
```

第一条命令从样例 CSV 算出 8.00 lx 和 9.67 lx，打印对第 3 节首句的修改建议。第二条用模拟入口核对两份配置和计算结果，再传入一个未知任务确认它会被拒绝。

## 测试 hmz 入口

hmz 0.4.0 的装饰器已通过导入检查。上次测试停在守护进程的权限检查。下一步是在能启动该进程的环境里运行：

```sh
hmz exec -f ./research_checkpoint -p budget.duration=30s demo
```

[Flow 文档](https://humanfia.ai/humanize/builder/flow) · [Flowverse 贡献指南](https://github.com/humanfia/flowverse/blob/main/CONTRIBUTING.md)
