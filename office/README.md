# HG Office — 하건님 전용 오피스 대시보드

`https://puleun58-collab.github.io/office/`

## 구조

```
office/
  index.html              화면 (렌더·상호작용·내장 기본 데이터)
  data.json               수치·마감·바로가기 데이터 (매일 갱신하는 파일)
  manifest.webmanifest    PWA 설정 (홈 화면 추가)
  assets/
    office-room.png       3D 아이소메트릭 남자 작업실 · 하치와레 캐릭터 (1200×1200 정사각, 방 전체가 잘리지 않게 크림 여백 확보)
    office-room.webp      같은 이미지 경량본 (137KB, 우선 로드)
    apple-touch-icon.png  180×180 (iOS 홈 화면 아이콘 · 방 안 하치와레와 같은 얼굴:
                          파란 머리는 눈썹 위에서 끝나고, 눈·볼·턱은 전부 흰색.
                          이마 가운데는 얕고 작은 ∧자 흰 가르마 하나뿐 — 파란 부분이
                          눈 옆으로 내려오는 깊은 V자(고양이상)는 금지)
    hachiware-icon-v5.png  같은 180×180 아이콘의 새 파일명 사본. iOS가 apple-touch-icon.png
                          구버전을 캐시하는 문제를 피하려고 index.html 은 이 파일을 절대 URL로 가리킵니다.
                          아이콘을 바꿀 때는 파일명의 v 번호를 올린 새 사본으로 교체하세요.
    아이콘을 바꿀 때는 index.html·manifest.webmanifest 의 `?v=` 숫자도 함께 올립니다(현재 아이콘 v=5).
    hachiware-icon-180.png 이전(v4) 아이콘 사본 — 지금 화면에서는 쓰지 않음(롤백용).
    icon-192.png / icon-512.png
    icon-maskable-512.png  안드로이드 마스커블(원형 마스크 대응, 여백 넓은 버전)
```

## 매일 갱신하는 법

`data.json` 한 파일만 고치면 됩니다. `index.html` 안의 `var FALLBACK = {...}` 는
`fetch('./data.json')` 이 실패할 때 쓰는 내장본이므로, 값이 어긋나 보이면 이 블록도
같이 맞춰 주세요(평소에는 고치지 않아도 됩니다).

- `snapshot` / `snapshotLabel` — 기준일 (예: `2026-11-30`, `11.30`)
- `stats` — 히어로 카드의 요약 알약 3개 (`tone`: `ok` | `warn` | `muted`)
- `rooms[]` — 5개 파트. `pin.x`/`pin.y`만으로 지도 위 알약(pill) 위치를 정합니다(0–100%).
  알약은 `이모지 + 방 이름` 한 덩어리이고, 우측 상단 작은 점이 상태(초록 정상 / 금색 주의 / 빨강 경보, `alert` 또는 `status`의 `warn`에서 자동)
  - `metrics` — 지표 타일 (2열)
  - `tasks` — 할 일 (`state`: `done` | `todo` | `warn`). `영끌·체험실`(`benefit`)·`응모실`(`entry`)의 tasks에는
    **접수한 체험단·공모전·경품의 당첨자 발표일**을 날짜순으로 올리고, 오늘 발표는 `warn`으로 둡니다(지난 발표일은 걷어냅니다).
  - `links` — 바로가기 버튼 (`url` 은 검증된 주소만)
- `deadlines[]` — 다가오는 일정. `due`(YYYY-MM-DD)만 넣으면 D-day는 화면에서 자동 계산.
  실제 마감(크몽 심사·지원금 등)과 가장 가까운 **당첨자 발표일**(`오늘 발표 · …`, `MM/DD~MM/DD 발표 · …`)을 날짜순으로 함께 넣습니다.

## 반영 시점

GitHub Pages는 푸시 후 보통 30~60초에 배포되고, CDN 캐시 때문에 `data.json` 변경이
최대 10분 정도 늦게 보일 수 있습니다. 사파리에서 당겨서 새로고침하면
`fetch` 가 `?t=` 를 붙여 다시 요청합니다.

## 홈 화면 추가 (iPhone)

사파리에서 위 주소 열기 → 공유 → **홈 화면에 추가**. `apple-mobile-web-app-capable`
+ `apple-mobile-web-app-title=HG Office` + `apple-touch-icon` 이 걸려 있어 전체 화면
앱처럼 열립니다.

아이콘 링크는 `sizes="180x180"` + 절대 URL(`https://puleun58-collab.github.io/office/assets/hachiware-icon-v5.png`)
로 걸려 있습니다. 루트에도 같은 이미지를 `apple-touch-icon.png` 로 두어, 사파리가 사이트 루트에서
자동으로 찾는 기본 경로(`/apple-touch-icon.png`)도 최신 아이콘을 가리키게 했습니다.
