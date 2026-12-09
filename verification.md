# 本地验证

- 命令：`python3 main.py`（Python 3.13，标准库 only，只 import os）
- 运行 1：`Wrote /output/entry.txt: 790 characters`，sha256 `28fabef566cf52de62c1d42f0d76b212771e45859953f97c2309be577d9814bd`
- 运行 2：同上，sha256 相同；`cmp` 确认两次输出字节完全一致（确定性 ✓）
- 门禁：UTF-8、790 字符（1–900 ✓）、805 字节、非空白 ✓
- 与 candidates.md 候选 1 原文逐字一致 ✓
- 仓库文件：main.py、README.md、LICENSE（MIT）、.makefun/owner.json、candidates.md（24 版）、scoring.md；kit/、requirements.json、kit.tar.gz 未动，不进仓库。

## 定稿全文（790 字）

Day 1: your agent pulls 400 expired home listings in your city — owners who tried to sell and failed. Day 2: it writes each one a short text: "Your listing expired. I have a buyer looking on your street — 10 minutes this week?" Days 3–5: it sends 400 texts from a $15 Twilio number, answers every reply, and books calls into a realtor's calendar. The realtor pays $100 per booked appointment, no sale needed. The funnel: 400 texts → 60 replies → 12 appointments → 2 no-shows = 10 paid × $100 = $1,000. Stripe takes $29; you keep $971. If only 7 appointments hold, you still make $700 and the realtor rebooks you for week two. First action today: pick one city, one realtor, ask for their calendar link. The $1,000 is the small money — the 400 owners who now know your name are the business.
