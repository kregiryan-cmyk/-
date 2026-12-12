#!/usr/bin/env python3
"""12/12 sat12-sns-day 카드에 14:00 인스타 카드뉴스 2종 복사 항목을 삽입한다."""
import json
import pathlib
import hashlib

ROOT = pathlib.Path(__file__).resolve().parent
PLAN = ROOT.parent.parent / "handoffs" / "🚀-비즈렌탈랩-웹앱-14시-인스타-반영-배포-7" / "plan.md"

plan = PLAN.read_text(encoding="utf-8")

def block_after(marker: str) -> str:
    i = plan.index(marker)
    start = plan.index("```", i) + 3
    if plan[start] == "\n":
        start += 1
    end = plan.index("\n```", start)
    return plan[start:end]

text1 = block_after("항목 1:")
text2 = block_after("항목 2:")

# label 추출 (plan 의 - label: `...` 줄)
def label_after(marker: str) -> str:
    i = plan.index(marker)
    j = plan.index("- label: `", i) + len("- label: `")
    k = plan.index("`", j)
    return plan[j:k]

label1 = label_after("항목 1:")
label2 = label_after("항목 2:")

print("label1:", label1)
print("label2:", label2)
print("len1:", len(text1), "sha1:", hashlib.sha1(text1.encode()).hexdigest())
print("len2:", len(text2), "sha1:", hashlib.sha1(text2.encode()).hexdigest())

path = ROOT / "tasks.json"
data = json.loads(path.read_text(encoding="utf-8"))

day = next(d for d in data["days"] if d.get("date") == "2026-12-12")
task = next(t for t in day["tasks"] if t.get("id") == "sat12-sns-day")
copies = task["copies"]

labels = [c["label"] for c in copies]
if label1 in labels or label2 in labels:
    raise SystemExit("이미 삽입되어 있습니다. 중단.")

anchor = "12:00 스레드 사진 프롬프트 (챗GPT용 · 캡처 후 업로드)"
before = "오늘 숏폼 대본 '카페 오픈, 커피머신만 사면 끝일까요?' (약 23초 · 5컷)"
ai = labels.index(anchor)
bi = labels.index(before)
assert bi == ai + 1, (ai, bi, labels)

new_items = [{"label": label1, "text": text1}, {"label": label2, "text": text2}]
copies[bi:bi] = new_items

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("삽입 완료. 새 순서:")
for i, c in enumerate(task["copies"][ai-1:bi+3], start=ai-1):
    print(i, c["label"])
