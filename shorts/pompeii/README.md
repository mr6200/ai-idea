# 세계의 미스터리 16화 · 폼페이의 엄마와 아이, DNA의 반전 (54초 · 실사 다큐 + 실제 사진)

- 본편 54초 + 썸네일 1.5초, 13장면 · 15문장
- 문서: `script.md`(대본 · 사실 확인 · 사진 출처), `youtube-metadata.md`, `storyboard.html` · `.png`
- 완성: `video/pompeii-shorts.mp4`, `thumbnail/thumbnail.png`

## 이번 편 메모 (다음 편은 이 폴더를 틀로 쓴다)

- 문장은 `build/lines.py`에만 적는다. `timeline.py`가 실제 TTS 길이를 재서 자막 · 장면 시간을 계산하고, 장면마다 문장 수는 `SPLIT`에 적는다. 문장 기준 등장 시각은 `gen_scenes.py`의 `at()`.
- 화면 레이어 변환은 4개씩 동시에 한다 (`build_all.sh --overlays`로 레이어만 다시 만들 수 있음).
- 「폼페이」라고만 쓰면 Seedream이 폐허를 그린다. 당시 모습은 `CITY`(멀쩡한 집 · 기와 · 온전한 기둥)로 적는다. 공통 문구(`LOOK`)에 장소를 넣으면 실험실 장면에도 화산이 섞인다.

## RunPod 사용액

AI 사진 22장 약 $0.59 + WAN 2.2 클립 3개 $0.90 = **약 $1.49**

## 다시 만들기

```
cd build && ./build_all.sh --render
```
