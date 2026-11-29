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
`fetch('./data.json')` 이 실패할 때 쓰는 내장본이므로 반드시 `data.json` 과 같은 내용이어야 합니다.
워크스페이스 루트에서 아래를 실행하면 두 파일이 자동으로 맞춰집니다.

```
python3 tools/sync_office_fallback.py           # data.json → index.html FALLBACK 동기화
python3 tools/sync_office_fallback.py --check   # 검사만 (다르면 exit 1)
```

- `snapshot` / `snapshotLabel` — 기준일 (예: `2026-11-30`, `11.30`)
- `stats` — 히어로 카드의 요약 알약 3개 (`tone`: `ok` | `warn` | `muted`)
- `rooms[]` — 5개 파트. `pin.x`/`pin.y`만으로 지도 위 알약(pill) 위치를 정합니다(0–100%).
  알약은 `이모지 + 방 이름` 한 덩어리이고, 우측 상단 작은 점이 상태(초록 정상 / 금색 주의 / 빨강 경보, `alert` 또는 `status`의 `warn`에서 자동)
  - `progress` — 상세 패널 맨 위의 목표 진행률 바. `{label, value, target, unit, goalLabel?, note?}`
    의 배열이며 `value / target` 으로 0~100% 를 계산해 얇은 웜톤 바로 그리고 우측에 `값 / 목표` 와 %를 표시합니다
    (`goalLabel` 을 주면 `300만 뷰`처럼 목표 표기를 짧게 씁니다). 100% 는 초록으로 바뀝니다.
    현재: 콘텐츠실 = 클립 팔로워 38/1,000명 · 90일 유효 조회수 7,241/300만 뷰, 수익화실 = 크몽 승인 1/9 · 미리캔버스 심사 20/20 · Gumroad 첫 매출 0/1, 영끌·체험실 = 네이버페이 11월 20,457/30,000원 · 오늘 체험단 발표 확인 0/4.
  - `metrics` — 지표 타일 (2열)
  - `tasks` — 할 일 (`state`: `done` | `todo` | `warn`). `영끌·체험실`(`benefit`)·`응모실`(`entry`)의 tasks에는
    **접수한 체험단·공모전·경품의 당첨자 발표일**을 날짜순으로 올리고, 오늘 발표는 `warn`으로 둡니다(지난 발표일은 걷어냅니다).
    `todo`·`warn` 항목은 상단 `📌 확인·대기만` 필터 목록에 그대로 모입니다.
  - `links` — 바로가기 버튼 (`url` 은 검증된 주소만)
- `deadlines[]` — 다가오는 일정. 각 항목은 `dueDate`(`YYYY-MM-DD`, 구 필드 `due` 도 같이 둠)와
  `roomId`(`content` | `revenue` | `benefit` | `entry` | `studio`), 표시용 `room`(방 이름), `note` 를 가집니다.
  D-Day 배지는 화면에서 한국 시간(`Asia/Seoul`) 기준으로 자동 계산합니다 — `D-DAY` 빨강 강조, `D-1`~`D-3` 주황,
  `D-4` 이상 기본, 지난 일정은 흐리게. 일정 줄을 탭하면 `selectRoom(roomId)` 로 그 방의 상세 패널이 열리고 부드럽게 스크롤됩니다.
  실제 마감(크몽 심사·지원금 등)과 가장 가까운 **당첨자 발표일**(`오늘 발표 · …`, `MM/DD~MM/DD 발표 · …`)을 날짜순으로 함께 넣습니다.

## 상단 필터

- `🏢 전체 파트` — 기본 화면(히어로 · 지도 · 5개 파트 목록 · 다가오는 일정).
- `📌 확인·대기만 (N)` — 전 방의 `todo`·`warn` 항목과 오늘(D-DAY) 일정만 한 목록으로 모읍니다.
  이때 지도와 5개 파트 목록은 숨기고, 각 줄을 탭하면 해당 방이 열립니다. N 은 그 목록의 항목 수입니다.
  같은 방에 오늘 D-DAY 일정이 있으면 그 방의 '오늘' 할 일은 중복 표시하지 않습니다.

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
