# 세계의 미스터리 12화 · 사막에서 혼자 움직이는 돌의 정체 (57초 · 실사 다큐 + 실제 사진)

- 본편 57초 + 맨 앞 썸네일 1.5초, 13장면 · 16문장, TTS `ko-KR-Chirp3-HD-Charon` 1.2배속
- 11화 `shorts/stonehenge/`를 틀로 씀 (영상 요청 번호 저장 · `archive()` · `real_tag()` · `photo()`)
- 대본 · 사실 확인 · 사진 출처 · TTS 검사: `script.md` / 업로드 정보: `youtube-metadata.md` / 콘티: `storyboard.html` · `.png`
- 완성 영상: `video/sailing-stones-shorts.mp4`, 썸네일: `thumbnail/thumbnail.png`

## 이번 편에 적용한 사용자 규칙

- 주제는 두 번째 추천 후보 4개 중 사용자가 고름 (첫 후보 4개는 사용자가 「다른 주제 더」를 요청)
- 실제 사진 8장면 (7장, 공공 영역 · CC BY · CC BY-SA, 화면과 설명란에 작가 · 라이선스), AI 영상 3장면, AI 사진 2장면
- 썸네일 전에 제목을 물어봄 → 추천안 「사막에서 혼자 움직이는 돌의 정체」
- 퀴즈 없음, 썸네일 포함 58.5초, 화면 위 라벨에 편 번호 없음

## 이번 편 메모

- 세계의 미스터리 중 처음으로 **풀린 미스터리**: 2013년 12월 20일 관측 사진(Norris 외, CC BY 1.0)과 2014년 PLOS ONE 논문 그림(CC BY 4.0)을 실제 자료로 씀
- 작가를 알 수 없는 공공 영역 사진(Racetrack14.jpg)은 출처를 못 적어 뺌
- 모든 AI 장면 프롬프트 앞에 `UP`(「Upright vertical portrait photo, eye-level view, horizon level across the frame, sky at the top」)을 붙여 옆으로 눕는 그림을 미리 막음
- Seedream은 크기 비유를 글자 그대로 그림 (「the size of a suitcase」 → 여행 가방) → 크기는 숫자로 씀
- 작업 중 Google Cloud TTS가 403(Permission denied)으로 막혀 사용자가 설정을 고친 뒤 이어서 만듦

## RunPod 사용액

AI 사진 12장 약 $0.32 + WAN 2.2 클립 3개 $0.90 = **약 $1.22**. 잔액은 완성 보고에 적음.

## 다시 만들기

```
cd build && ./build_all.sh --render
```

`footage/`(AI 클립 · 사진)와 `photos/`(실제 사진)는 커밋되어 있어 RunPod 없이 다시 빌드됩니다.
