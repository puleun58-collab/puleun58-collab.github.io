# HG Office — 하건님 전용 오피스 대시보드

`https://puleun58-collab.github.io/office/`

## 구조

```
office/
  index.html              화면 (렌더·상호작용·내장 기본 데이터)
  data.json               수치·마감·바로가기 데이터 (매일 갱신하는 파일)
  manifest.webmanifest    PWA 설정 (홈 화면 추가)
  assets/
    office-room.png       3D 아이소메트릭 남자 작업실 · 치이카와 캐릭터 (1440×1080, 밝은 미드센추리 작업실)
    office-room.webp      같은 이미지 경량본 (168KB, 우선 로드)
    apple-touch-icon.png  180×180 (iOS 홈 화면 아이콘 · 전용 치이카와 얼굴 클로즈업)
    icon-192.png / icon-512.png
    icon-maskable-512.png  안드로이드 마스커블(원형 마스크 대응, 여백 넓은 버전)
```

## 매일 갱신하는 법

`data.json` 한 파일만 고치면 됩니다. `index.html` 안의 `var FALLBACK = {...}` 는
`fetch('./data.json')` 이 실패할 때 쓰는 내장본이므로, 값이 어긋나 보이면 이 블록도
같이 맞춰 주세요(평소에는 고치지 않아도 됩니다).

- `snapshot` / `snapshotLabel` — 기준일 (예: `2026-11-30`, `11.30`)
- `stats` — 히어로 카드의 요약 알약 3개 (`tone`: `ok` | `warn` | `muted`)
- `rooms[]` — 5개 파트. `pin.x`/`pin.y`(0–100%), `pin.label`(`top`/`bottom`/`left`/`right`)
  - `metrics` — 지표 타일 (2열)
  - `tasks` — 할 일 (`state`: `done` | `todo` | `warn`)
  - `links` — 바로가기 버튼 (`url` 은 검증된 주소만)
- `deadlines[]` — 이번 주 마감. `due`(YYYY-MM-DD)만 넣으면 D-day는 화면에서 자동 계산

## 반영 시점

GitHub Pages는 푸시 후 보통 30~60초에 배포되고, CDN 캐시 때문에 `data.json` 변경이
최대 10분 정도 늦게 보일 수 있습니다. 사파리에서 당겨서 새로고침하면
`fetch` 가 `?t=` 를 붙여 다시 요청합니다.

## 홈 화면 추가 (iPhone)

사파리에서 위 주소 열기 → 공유 → **홈 화면에 추가**. `apple-mobile-web-app-capable`
+ `apple-mobile-web-app-title=HG Office` + `apple-touch-icon` 이 걸려 있어 전체 화면
앱처럼 열립니다.
