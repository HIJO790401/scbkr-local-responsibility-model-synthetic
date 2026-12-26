# SCBKR · Synthetic rule preview

**Wen-Yao Hsu (許文耀／沈耀888π)** · Interface example v1.0.0

這份範例使用虛構的博物館海報校稿流程，展示規則匹配與工具限制。
所有結果都只供預覽。範例沒有帳號、授權、簽名、發佈、寫入或模型呼叫功能。

Run with Python 3.11 or newer from this folder. No packages or network are required.

```console
python -B scbkr_api.py
python -B scbkr_api.py --text "Blue Kite proof ready on hold"
python -B scbkr_api.py --tool bulk-uploader
python -B -m unittest -v
```

| Example | Rule matches | Tool matches |
| --- | --- | --- |
| Blue Kite proof ready | yes | yes |
| Proof on hold | no | no |
| Bulk uploader with a ready proof | yes | no |

## Python API

```python
from scbkr_api import simulate

result = simulate({
    "task_type": "caption",
    "workflow": "gallery",
    "action": "publish",
    "resource_kind": "poster",
    "tool": "proof-viewer",
    "text": "Blue Kite proof ready",
})
assert result["matched"] and result["tool_would_match"]
assert not result["authorized"] and not result["executed"]
```

Supply exactly six nonempty strings. The four scope fields match exactly.
Both required phrases must occur in the text, ignoring case. A hold cancels
the match and denied tools take precedence. The simulation assumes that
the example is eligible for evaluation. It never grants permission.

`synthetic.rules.json` describes Subject, Causality, Boundary, Knowledge
and Responsibility for this example. The sample digest detects accidental
file substitutions. It does not establish authorship. The twelve examples
cover this fixture only. The desktop application, commercial service,
licensed rules and production validation are outside this distribution.

All rights reserved. See [LICENSE](LICENSE) for distribution terms.
