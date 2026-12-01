#!/usr/bin/env python3
"""릴스 첫 5초 장면표 — 제목·첫 5초 검사(.claude/skills/title-first-five-check)용 (2026-12-01).
spec의 src·start·crop 그대로 첫 5초를 0.5초 간격 10컷으로 뽑아 한 장(5x2)으로 저장한다.
이 장면표를 직접 보고 검사 6항목을 작성한 뒤 spec "check5"에 기록해야 reel.py가 렌더한다.
사용: python3 first5.py spec.json [out.jpg]   (기본 out: spec 옆 first5.jpg)"""
import json, sys, subprocess, pathlib
sp = pathlib.Path(sys.argv[1]); s = json.load(open(sp))
out = sys.argv[2] if len(sys.argv) > 2 else str(sp.with_name("first5.jpg"))
crop = ("crop=" + s["crop"] + ",") if s.get("crop") else ""
vf = (f"{crop}fps=2,scale=320:-2,"
      "drawtext=text='%{pts\\:hms}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6,"
      "tile=5x2:padding=6:color=black")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s.get("start", 0)), "-t", "5", "-i", s["src"],
                "-vf", vf, "-frames:v", "1", "-q:v", "3", out], check=True)
print("saved", out)
print("""다음: 이 장면표 + 원본 첫 5초 대사·자막을 보고 title-first-five-check 6항목을 쓴다.
spec에 넣을 것 → "check5": {"expect": "기대 한 문장", "verdict": "기대가 보임|일부만 보임|기대가 안 보임|확인할 자료 부족",
  "evidence": "0~5초 어느 화면·대사·자막이 근거인지", "title_fix": "수정 제목", "first5_fix": "화면/대사/자막 수정안(start 조정 등)",
  "next_scene": "이어 보여 줄 장면", "verify": "직접 확인할 것"}""")
