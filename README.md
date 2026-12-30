# 10

HI 리커버리 회원 모집 릴스 작업 파일입니다.

## 영상 (`videos/`)

| 버전 | 내용 |
|---|---|
| v25 | 원본 (배지: 선착순 10명) |
| v26 | 배지 교체: 선착순 마감 / 딱 10명만! (스티커 스타일) |
| v27 | 배지 교체: 선착순 마감 / 단 10명만 (검정 바탕, 명조) |
| **v28** | **최신.** 시작 화면 추가 + 배지: 선착순 마감 / 단 10명 모집 (남색·노랑, G마켓 산스) |

모든 영상은 무음입니다.

## 다시 만들기

```bash
scripts/setup.sh        # 폰트 내려받기, build/ 준비
scripts/build_v28.sh    # 결과: build/v28.mp4
```

문구와 디자인은 `scripts/v28_intro.py`에서 수정합니다.
이전 버전은 `scripts/setup.sh all` 실행 후 `build/`에서
`python3 ../scripts/v26.py`(결과: `out.mp4`) 또는 `python3 ../scripts/v27.py`(결과: `v27.mp4`)로 만듭니다.

## 세로형 카드뉴스 (`cardnews/`)

완성본은 `cardnews/out/` (4:5, 2160×2700 PNG 6장), 문구는 `cardnews/render.js`의 `cards`에서 수정합니다.

```bash
pip install numpy opencv-python-headless
cd cardnews && npm install && npm run build   # Playwright(Chromium) 필요
```
