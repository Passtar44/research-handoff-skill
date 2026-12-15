"""Offline contract smoke check, not the hmz runtime."""
import asyncio
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import tomllib
from types import ModuleType
from unittest.mock import patch

root = Path(__file__).resolve().parent
name = "research_checkpoint"
flow = tomllib.loads((root/name/"hmz.toml").read_text())
ref = tomllib.loads((root/"verse"/name/"hmz.toml").read_text())
assert flow["id"] == name and flow["url"] == ref["ref"]["url"]
assert flow["entries"][name]["function"] == "__init__:" + name
mock = ModuleType("hmz.flows")
mock.AgentCollection = mock.EnvCollection = mock.FlowContext = mock.FlowParams = object
mock.flow = lambda **kwargs: lambda func: func
with patch.dict(sys.modules, {"hmz": ModuleType("hmz"), "hmz.flows": mock}):
    entry = runpy.run_path(str(root/name/"__init__.py"))[name]
def invoke(task):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        asyncio.run(entry(task, agents=None, envs=None, params=None, ctx=None))
    return json.loads(out.getvalue())
r = invoke("demo")
assert r["group_means_lx"] == [3, 13] and r["pooled_lx"] == "9.67"
assert r["proposed"] == "8.00 lx" and r["state"] == "awaiting_author_review"
try:
    invoke("not-demo")
except ValueError:
    pass
else:
    raise AssertionError("Unexpected input accepted")
print("PASS: TOML linkage, stubbed entry, synthetic means, unknown task rejection (not hmz)")
