# 뇌의 비밀 2화 · 이 글자 무슨 색이에요? 10초 뇌 테스트 (58초 · 체험형 그래픽)

- 본편 58초 + 맨 앞 썸네일 1.5초, 9장면 · 14문장, TTS `ko-KR-Chirp3-HD-Charon` 1.2배속
- 1화 `shorts/brain-illusions/`를 틀로 씀: HyperFrames 화면(`hf/`, 생성기 `build/gen_hf.py`), earshot 소리(`build/mix.py`), Whisper large-v3-turbo 검사
- 대본 · 사실 확인 · 소리 · TTS 검사: `script.md` / 업로드 정보: `youtube-metadata.md` / 콘티: `storyboard.png`
- 완성 영상: `video/brain-stroop-shorts.mp4`, 썸네일: `thumbnail/thumbnail.png`

## 만드는 방법

```
cd build && ./build_all.sh --render     # 전체 (HyperFrames 렌더 약 2분)
python3 gen_storyboard.py               # 렌더 뒤 콘티
```

## 이번 편 메모

- 1화 틀에서 바꾼 것: `gen_hf.py`의 장면 함수(테스트 단어 격자 `grid_words`, 줄어드는 시간 막대 `timer`), `timeline.py`, `mix.py`의 효과음 시각, 썸네일 · 콘티 문구
- `hyperframes check`가 잡은 오류: 처음부터 보이는 요소를 `fromTo`로 움직일 때 끝 값에도 `opacity: 1`을 넣어야 함(`gsap_cold_seek_hidden_fromto_missing_reveal`). 3초 넘게 화면이 멈추면 경고(`dead_stretch`) → 스트룹 카드를 천천히 키움
- 큰 글자(300px)는 너비 440px 상자에서 두 줄로 쪼개져서 큰 글자는 920px 상자 + `white-space: nowrap`
- 영상 3.8MB → Drive에 영상도 직접 올림

## RunPod 사용액

사용하지 않음 ($0).
