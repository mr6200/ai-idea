# 뇌의 비밀 1화 · 어느 선이 더 길까? 99%가 틀리는 착시 (53초 · 체험형 그래픽)

- 본편 53초 + 맨 앞 썸네일 1.5초, 8장면 · 15문장, TTS `ko-KR-Chirp3-HD-Charon` 1.2배속
- **새 시리즈 「뇌의 비밀」** (사용자 선택, 2026-12-03). 화면 맨 위 라벨은 「뇌의 비밀」
- **처음으로 HyperFrames로 만든 편**: 화면은 HTML + GSAP (`hf/`), 효과음 · 배경음악은 earshot, TTS 검사는 Whisper large-v3-turbo
- 대본 · 사실 확인 · 소리 · TTS 검사: `script.md` / 업로드 정보: `youtube-metadata.md` / 콘티: `storyboard.png`
- 완성 영상: `video/brain-illusions-shorts.mp4`, 썸네일: `thumbnail/thumbnail.png`

## 만드는 방법

```
cd build && ./build_all.sh --render     # 전체 (HyperFrames 렌더 약 2분)
python3 gen_storyboard.py               # 렌더 뒤 콘티
```

| 파일 | 하는 일 |
|---|---|
| `build/timeline.py` | 자막 · 내레이션 타이밍(CUES)과 장면 구간(SCENES). 모든 등장 시각의 기준 |
| `build/gen_hf.py` | HyperFrames 프로젝트(`hf/index.html`, `hf/compositions/*.html`) 생성. 착시 그림을 좌표로 그리고, 등장 시각을 내레이션에 맞춤 |
| `build/gen_narration.py`, `tts_check.py` | Google TTS 내레이션, Whisper large-v3-turbo 검사 |
| `build/mix.py` | 내레이션 + earshot 배경음악 + 효과음 26개 믹스 (`sfx/`) |
| `build/gen_thumbnail.py` | 썸네일 (HTML → Playwright 캡처) |
| `build/build_all.sh` | 전체 순서. `--render`면 HyperFrames 렌더(소리 없음) 뒤 ffmpeg로 썸네일 1.5초 + 사운드트랙 + −14 LUFS |

## 이번 편 메모

- HyperFrames 규칙: 장면마다 `compositions/<id>.html` 하나, 루트 · 호스트 · 타임라인 id 통일, GSAP가 움직이는 요소엔 CSS transform을 두지 않음(가운데 정렬은 `xPercent: -50`), `hyperframes check --json`으로 검사
- `hyperframes check`의 `outside_safe_zone` 경고(자막이 쇼츠 하단 UI 근처)는 채널의 기존 자막 위치를 지키려고 받아들임. 자막은 y 1340부터
- 「같은 …!」 도장이 처음엔 자막과 겹쳐서 화면 위쪽(y 380)으로 옮김
- `build_all.sh`에서 `set -- $p`가 스크립트 인자(`--render`)를 덮어써 렌더가 건너뛰어졌던 문제 → `MODE`에 먼저 저장
- earshot `make`에 디자인 이름을 글로 주면 엉뚱한 것(bed/creak = 삐걱이는 침대)이 나옴 → `--sound <디자인 id>`로 정확히 지정

## RunPod 사용액

Seedream 사진 4장 약 $0.11 (AI 영상 없음). 잔액은 완성 보고에 적음.
