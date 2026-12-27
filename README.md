# SCBKR · 用你的規則檢查 AI 回答

**Wen-Yao Hsu (許文耀／沈耀888π)** · Windows 2.3.3 · Python example v1.0.0

[Microsoft Store 免費下載](https://apps.microsoft.com/detail/9n1smmbl6j4d) · [比較免費版與商業合作](https://silentschool.studio/zh/demo/scbkr) · [Product overview in English](https://silentschool.studio/en/demo/scbkr)

## Windows 免費版

連接本機模型或相容的 API。你可以自己寫規則，也能請模型擬稿，審閱後簽名確認。在工作台、聊天與資料中心問答中，SCBKR 會依規則檢查適用的回答。偵測到違規就攔下，無法判定就交回你確認。你可以回看判定紀錄。

以客服回信為例，假設你規定「未核准前不可承諾退款」，免費版偵測到草稿違反規則時會攔下回答。是否寄出由你決定。免費版不會代你簽核或執行外部操作。

換個說法可能漏判，模型也可能誤判。符合規則的回答仍可能有事實錯誤，重要決定請親自複核。使用外部 API 時，服務商可能收到相關文字、規則和依據，並依用量收費。

## 商業合作

團隊可洽談把審核接進現有工作流程。例如，客服回信先交主管核准，核准後若有改稿就退回重審，並保留審核紀錄。雙方先選一項流程，用合成案例試做，逐案約定整合範圍、交付內容、驗收標準與授權條件。[洽談專案](https://silentschool.studio/zh/demo/scbkr#scbkr-commercial)

## 這個 GitHub 範例能做什麼？

用 Python 在本機試跑虛構的博物館海報校稿案例，觀察規則和工具是否符合條件。結果僅供預覽，不會授權或執行操作。比對結果只適用於所附的 12 個合成案例，不能用來推算實際使用時的準確率。

## SCBKR for Windows · Free edition

Connect a local model or compatible API. Write a rule or ask the model to draft one, then review, sign and confirm it. SCBKR checks eligible replies in the workbench, chat and data Q&A. It blocks detected violations and returns uncertain cases to you. You can review past decisions.

For example, set a rule against promising refunds without approval. The app blocks a draft if it detects a violation. You decide whether to send it. The app cannot approve or execute external actions for you.

Different wording can lead to missed violations, and models can make mistakes. A reply can follow your rules and still contain factual errors. Review important decisions yourself. External API providers may receive relevant text, rules and evidence and charge usage fees.

## Commercial projects

Teams can [discuss a pilot](https://silentschool.studio/en/demo/scbkr#scbkr-commercial) for one workflow. A support team could require supervisor approval before sending a reply, return edited drafts for review and keep a decision record. We can test the workflow with synthetic cases and agree on integration scope, deliverables, acceptance criteria and licensing terms for each project.

## Offline example · 離線範例

This repository simulates rule and tool matching for a fictional museum poster. It previews outcomes without granting permission or executing actions. The 12 synthetic cases illustrate this example only and do not estimate accuracy in real use.

需要 Python 3.11 以上版本。從這個資料夾執行，無需連網或安裝其他套件。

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

Pass six nonempty strings as shown above. Try the three commands to compare a ready proof, a hold and a different tool. The sample file checksum helps detect an accidental change. It cannot identify the author.

All rights reserved. See [LICENSE](LICENSE) for distribution terms.
