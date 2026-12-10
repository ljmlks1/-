# 제작 도구 선택표

모두 "코드로 매 프레임을 그려서 → 헤드리스 브라우저/Skia로 렌더 → ffmpeg로 MP4" 방식이다. 생성형 비디오가 아니다.

| 만들 영상 | 도구 | 위치 | 시작 방법 |
|---|---|---|---|
| 다큐·역사·설명형 롱폼 (사진, 지도, 숫자, 증거판, 한 번에 이어지는 카메라) | cinematic-film 스킬 | `~/.cinematic-skill` | `/cinematic-film` 또는 "~에 대한 90초 다큐 만들어줘" |
| 스타일이 분명한 짧은 영화 (유화, 수채, 우키요에, 뉴스릴, 위성 브리핑 등 99종) | lemo-opuscar 플러그인 | `~/lemo-opuscar` (`styles/README.md`가 목록) | `/lemo-opuscar:lemo-opuscar` 또는 "Watercolor 스타일로 45초 영화" |
| 캐릭터 애니메이션 (손그림 붓 터치, 감정·표정, 장면 전환) | ClaudeAnimationBase (p5.js + p5.brush) | `/home/user/ClaudeAnimationBase` | `ANIMATION_GUIDE.md`를 읽고 `src/scenes/`에 장면 작성 → `node render.mjs --clip --soft-gl --out=out/video.mp4` |
| 가사·음악 싱크 MV (박자 맞춤 컷, 타이포) | pdoom-video (three.js + bun + Vite) | `/home/user/pdoom-video` | `docs/ENGINE.md`, `docs/TREATMENT.md` 참고 |
| 위 MV의 원본(p5 버전) 참고 | PDoomVideo | `/home/user/PDoomVideo` | `STORYBOARD.md`, `ANIMATION_GUIDE.md` |

## 프롬프트·사례 참고자료 (읽기 전용)

- `/home/user/opus-video-prompts`: 중국어 자료. 바로 쓸 수 있는 프롬프트 18개와 사례 54개.
- `/home/user/awesome-claude-5-5-videos`: 사례 597개, 모델별 비교와 실증 연구. `docs/library.md`부터 본다.
- `/home/user/awesome-opus5-5-videos`: 프롬프트 703개(`prompts/`, `data/videos.json`).

## 이 환경에서 주의할 점

- GPU가 없다. p5.brush 수채 채우기는 매우 느리므로 `--soft-gl`을 쓰고, 수채 채우기는 다른 표현으로 바꾼다.
- 롱폼(8분 이상)은 한 번에 렌더하지 않는다. 섹션별로 렌더한 뒤 ffmpeg concat으로 이어 붙인다.
- 외부 사진은 라이선스를 기록한다(cinematic-film의 `credits.md`). 수익 창출 채널에서는 필수다.
