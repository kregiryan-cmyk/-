#!/usr/bin/env python3
import json
import pathlib

p = pathlib.Path("tasks.json")
d = json.loads(p.read_text(encoding="utf-8"))

day = next(x for x in d["days"] if x["date"] == "2026-12-11")
card = next(t for t in day["tasks"] if t["id"] == "fri11-shorts")

new = [
    {
        "label": "12:00 점심 스레드 (프차 가맹비 0원·필수 장비 현실 · 추천 커뮤니티: 창업 / 자영업)",
        "text": "가맹비 0원에 창업비 2천만 원 지원해 준다는 프차 카페 광고 보면서 든 생각인데,\n결국 에스프레소 머신이랑 쇼케이스, 제빙기 같은 필수 장비값은 고스란히 점주 몫이더라구.\n본사 지원금에 혹해서 계약했다가 오픈 직전에 장비값으로 통장 털리는 분들 진짜 많아.\n가맹비 깎아주는 것보다 필수 장비 분납이 되는지가 훨씬 중요한 거 같아.",
    },
    {
        "label": "12:00 스레드 첫 답글용 상담 링크 3종 (반응 올라온 1~2시간 뒤)",
        "text": "카카오톡 1:1 상담: http://pf.kakao.com/_uXVxeX/chat\n네이버 폼 간편 신청: https://naver.me/xAf8UFw1\n비즈렌탈랩 블로그: https://blog.naver.com/jibdon\n직통 문의: 010-2821-2942",
    },
    {
        "label": "12:00 스레드 사진 프롬프트 (챗GPT용)",
        "text": "세로 3:4, 살짝 기운 핸드폰 스냅 구도. 밝은 테이크아웃 카페 카운터 위의 에스프레소 머신과 커피 그라인더, 쇼케이스 일상 전경. 따뜻한 조명, 배경 자연스럽게 아웃포커싱. 간판·상호명·로고·전화번호·주소 및 인위적 소품 세팅 없음, AI 느낌 배제.",
    },
]

labels = [c["label"] for c in card["copies"]]
if any(n["label"] in labels for n in new):
    raise SystemExit("이미 들어 있음 — 중단")

# 10:00 블로그 항목 바로 뒤에 삽입
idx = next(i for i, c in enumerate(card["copies"]) if c["label"].startswith("10:00 블로그"))
card["copies"][idx + 1:idx + 1] = new

p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("copies:", len(card["copies"]))
for c in card["copies"]:
    print(" -", c["label"])
