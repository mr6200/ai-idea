# 뇌의 비밀 3화 · 눈 감고 따라 해 보세요, 점이 사라집니다 (59초 · 체험형 그래픽)

- 본편 59초 + 맨 앞 썸네일 1.5초, 7장면 · 16문장, TTS `ko-KR-Chirp3-HD-Charon` 1.2배속
- 2화 `shorts/brain-stroop/`를 틀로 씀: HyperFrames 화면(`hf/`, 생성기 `build/gen_hf.py`), earshot 소리(`build/mix.py`), Whisper large-v3-turbo 검사
- 대본 · 사실 확인 · 소리 · TTS 검사: `script.md` / 업로드 정보: `youtube-metadata.md` / 콘티: `storyboard.png`
- 완성 영상: `video/brain-blindspot-shorts.mp4`, 썸네일: `thumbnail/thumbnail.png`

## 만드는 방법

```
cd build && ./build_all.sh --render     # 전체 (HyperFrames 렌더 약 2분)
python3 gen_storyboard.py               # 렌더 뒤 콘티
```

## 이번 편에서 새로 한 것

- **타이밍 자동 맞춤** (`timeline.py`): 문장 목록 + 「문장 앞 쉼」만 적으면, TTS 캐시에서 실제 길이를 읽어 자막 · 장면 시각을 계산(캐시가 없으면 글자 수로 어림잡음). `gen_hf.py` · `mix.py`의 모든 등장 · 효과음 시각은 문장 기준(`C[i]`, `CE[i]`)이라 음성이 바뀌면 다시 돌리기만 하면 됨. 다음 편부터 이 방식을 씀
- 덕분에 TTS가 403으로 막혔을 때(2026-12-17) 화면을 먼저 만들어 두고, TTS가 풀린 뒤 그대로 맞출 수 있었음
- `build_all.sh`는 내레이션을 한 번 먼저 만들어 캐시를 채운 뒤 타이밍을 계산
- 「맹점」처럼 받아쓰기가 계속 틀리는 핵심 단어는 실제 발음(「맹쩜」)이나 쉼(「문어 눈에는, 맹점이」)으로 `SPOKEN`에 적어 해결

## RunPod 사용액

Seedream 문어 눈 사진 2장 약 $0.05. 잔액은 완성 보고에 적음.
