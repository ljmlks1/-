#!/bin/sh
# 애니메이션 유튜브 제작 도구 일괄 설치 (클라우드 세션이 새로 시작될 때마다 실행)
# 사용: sh ops/video-setup/setup-video-tools.sh
set -e
H=/home/user
clone() { [ -d "$H/$2/.git" ] || git clone --depth 1 "https://github.com/$1.git" "$H/$2"; }

# 1) 시스템 라이브러리 (skia, 테스트 음성)
command -v espeak-ng >/dev/null || { apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libgl1 libfontconfig1 espeak-ng; }

# 2) ffmpeg 7+ (Ubuntu 기본은 6.1이라 Lemo-Opuscar가 거부함)
if ! ffmpeg -version 2>/dev/null | head -1 | grep -q 'version [7-9]'; then
  t=$(mktemp -d); curl -sSfL -o "$t/ff.tar.xz" https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz
  tar xf "$t/ff.tar.xz" -C "$t"; cp "$t"/ffmpeg-*-static/ffmpeg "$t"/ffmpeg-*-static/ffprobe /usr/local/bin/; rm -rf "$t"
fi

# 3) cinematic-skill (Skia 다큐/설명 영상)
[ -d "$HOME/.cinematic-skill" ] || git clone --depth 1 https://github.com/Moh4696/cinematic-skill.git "$HOME/.cinematic-skill"
bash "$HOME/.cinematic-skill/install.sh" --claude
pip install -q -r "$HOME/.cinematic-skill/requirements.txt"

# 4) Lemo-Opuscar (99개 스타일 라이브러리, 플러그인)
claude plugin marketplace add lemomo-ai/lemo-opuscar || true
claude plugin install lemo-opuscar@lemolab || true
PL=$(find "$HOME/.claude/plugins" -path '*lemo-opuscar/scripts/setup.sh' | head -1)
[ -n "$PL" ] && sh "$PL" && sh "$PL" deps

# 5) Clawd 손그림 애니메이션 키트 + 참고 원본
clone JohnHeibel/ClaudeAnimationBase ClaudeAnimationBase && (cd "$H/ClaudeAnimationBase" && npm install --no-audit --no-fund)
clone JohnHeibel/PDoomVideo PDoomVideo && (cd "$H/PDoomVideo" && npm install --no-audit --no-fund)
clone mexicat/pdoom-video pdoom-video && (cd "$H/pdoom-video/app" && bun install)

# 6) 프롬프트·사례 모음 (읽기 전용 참고자료)
clone joeseesun/opus-video-prompts opus-video-prompts
clone athemeroy/awesome-claude-5-5-videos awesome-claude-5-5-videos
clone yihui-dev/awesome-opus5-5-videos awesome-opus5-5-videos

python3 "$HOME/.cinematic-skill/skills/cinematic-film/scripts/check_setup.py" | tail -3
echo "설치 완료"
