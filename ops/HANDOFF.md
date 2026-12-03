# 인스타 캐러셀 운영 인수인계 (2026-12-03 22:00 KST 기준)

이 문서 하나로 새 대화창에서 그대로 이어서 운영한다. 사용자와는 **한국어로**, 짧게.

## 계정·게시 경로
| 계정 | 브랜드 | 게시 경로 | 확인 |
|---|---|---|---|
| @legendhumormeme (유머밈어워드) | humor(주황) | vidIQ, platformAccountId 29028458450154197 | 확인 없이 자동 게시·예약 |
| @issue.ap (이슈압축) | issue(초록) | **Upload-Post** user "default", platforms ["instagram"]만 (TikTok·YouTube·LinkedIn 금지) | 만들어서 보여주고 '올려' 후 게시 |
- vidIQ의 이슈압축 연결은 끊김(재연결 안 함). 유머밈 vidIQ 연결은 12/3 오후 재연결됨. 연결 끊기면 vidiq_social_account_connect로 링크 주기.
- vidIQ 크레딧 ≈1(12/17 갱신) → 검색·인사이트 툴 불가, 게시·업로드는 0크레딧.

## 제작 파이프라인
- 렌더: `cd ops/items && python3 ../templates/build.py <ID>/spec.json <ID>` (spec: brand, slug, cover{photo,pos,tag,title,credit}, pages[{photo,pos,cap,title,body,teaser,credit}], end.body2, 사진 경로는 절대경로, 강조는 `<a>..</a>`, 줄바꿈 `<br>`)
- 로또: `python3 ../templates/lotto.py LOTTO_new humor` / 연금복권: `python3 ../templates/pension.py PEN<회차> humor <회차>` (네이버 위젯 파싱)
- 수집 스크립트(ops/handoff/에 복사본, 스크래치패드로 옮겨 사용): rank.js(네이버 연예 랭킹), ensearch.js "<검색어>"(뉴스 최신순 링크), ent.js <url..>(본문), eimgs.js <url..>(기사 사진), titles.js(제목·시각), comm.js(커뮤니티 레이더), pen.js <url>(페이지 텍스트)
- 사진 받기: `curl -s -e https://n.news.naver.com/ -o f "https://imgnews.pstatic.net/image/..."`, NASA는 images-api.nasa.gov (퍼블릭 도메인)
- 게시(유머밈): git commit/push → vidiq_upload_image(raw.githubusercontent.com/ljmlks1/-/<SHA>/ops/items/<ID>/<slug>-N.jpg) → vidiq_social_post_draft_create(publishAt 있으면 예약, 없으면 즉시) → vidiq_social_post_publish(postId, revision) → status 확인. 워커 재시작으로 publish가 "did not run"이면 다시 호출.
- 기록: ops/queue/ledger.json(items, weekly_events, humor_daily_slots), ops/evidence/<ID>.md(기사 2곳 대조), ops/items/<ID>/caption.txt. 커밋 끝에 Co-Authored-By/Claude-Session 줄.
- 브랜치: claude/instagram-agent-skill-setup-im1twr

## 규칙 (상세는 ops/agents/humor-legendhumormeme.md 맨 아래가 최신, ops/agents/issue-issueap.md, ops/WEEKLY_EVENTS.md)
- 유머밈 하루 5칸: 평일 07:30·12:10·15:30·18:30·21:30 / 토 09:00·12:00·15:00·18:00·23:00 / 일 09:30·12:30·15:30·18:30·21:30. 블로그 drafts(ArtifactData url https://claude.ai/artifact/9A9TkJDELb6dCCz8QrWCgm, collection drafts) 1순위 + 네이버 연예 랭킹 상위 이슈.
- 속보: 하루 최대 2건, 즉시(정규 칸 30분 이내면 +40분). 범죄·사망·사고·정치·성범죄·마약 제외(사용자가 직접 요청한 건 예외, 예: 워런 버핏 별세).
- 공통 제외: 정치, 성범죄, 마약, 일반인 얼굴 추측, 외모 비하, 실존 인물 성적 이미지(12/2 화사·솔라 합성 이미지 표지 요청 거절함). 없는 사실·가짜 인용 금지, 기사 2곳 대조.
- 후킹·CTA 최대, 원본 사진 자유(짧은 출처 표기만).
- 요일 이벤트: 토 로또(20:47~), 목 연금복권(19:37~, pension.py), 음방 1위 화~일(이번 주 더쇼·쇼챔피언·엠카 모두 1위 기사 없어 건너뜀 → 평일 음방 빼고 금토일만 남길지 사용자에게 물어둠, 답 없음), 매일 08:47 전날 예능 픽. 릴스 중단.
- 사용자가 "유머밈에 올려"라고 하면 이슈압축 소재도 humor 브랜드로 바꿔 유머밈에 올림(IC048→LC071, IC049→LC072).

## 현재 예약 (유머밈, vidIQ)
- 12/3: 15:30 LC056 아이폰 듀오 · 16:40 LC071 종부세 통과 · 18:30 LC053 린 · 20:00 LC052 이지혜(재예약) · 21:30 LC061 삼성 로봇 (07:30 LC051 전현무는 연결 끊김으로 실패 후 재게시 완료)
- 12/4: 07:30 LC062 스페이스X·테슬라 · 12:10 LC058 김재중 AI 1위 · 15:30 LC059 김장훈 · 18:30 LC064 코털필터 · 21:30 LC065 스팀 AI게임 (가득)
- 12/5(토): 09:00 LC067 아폴로13 · 12:00 LC066 화사 마이크 · 15:00 LC069 달 시계 · 18:00 LC070 엔비디아 우주서버 · 23:00 LC072 아파트값 하락 (가득)
- 12/6(일): 09:30 LC073 오픈AI 초지능 · 12:30 LC074 박정수 유퀴즈 → **다음 빈 칸 12/6 15:30**
- 오늘 게시 완료: LC063 전도연(12/2), LC068 워런 버핏(12/2), PEN344 연금복권 https://www.instagram.com/p/DgfEue6IJv8/
- 사용된 블로그 id는 ledger items의 blog_id. 미사용 예: 2026-11-30_X2 제미나이4, 2026-11-30_1900 정년 65세, 2026-11-30_1030 공공매입, 2026-12-01_F1/F2(KT 냅냅·모두의AI), 2026-12-02_F2(AI채팅 FBI, 범죄성 주의) 등.

## 대기 중 / 열린 질문
- 이슈압축: 대기 게시물 없음(IC048·IC049는 유머밈으로 교체). 매일 13:37 회차에 1건 만들어 SendUserFile로 보여주고 '올려' 받으면 Upload-Post로 게시.
- ig-viral 레퍼런스 계정 학습: vidIQ 크레딧 부족·인스타 직접 열람 차단 → 사용자가 비슷한 계정 핸들 6~12개 주면 진행.
- 커뮤니티 레이더(dcinside·네이트판·인스티즈)는 소재 레이더로만, 사실은 기사로.

## 트리거(예약 작업) — 이 대화로 옮김
속보 감시(:52 9~23시 홀수), 정기 제작(08:37·13:37·18:37), 전날 예능 픽(08:47), 음방 1위(화~금 19:17, 토·일 16:47), 연금복권(목 19:37), 로또(토 20:47). 각 프롬프트는 이전과 동일.
