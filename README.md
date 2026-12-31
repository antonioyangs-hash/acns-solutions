# ACNS 전자문서 솔루션 랜딩 페이지

(주)에이씨엔에스(ACNS) Trust Suite 제품·업무 가이드 페이지

- 게시 주소: https://solutions.acns.co.kr/
- 회사 홈페이지: https://www.acns.co.kr
- 문의: docu@acns.co.kr

## 구성

- `index.html`: 솔루션 목록
- `products/`: 제품 8종
- `keywords/`: 업무 가이드 8종
- `videos/`: 업무 질문 영상 페이지(원고 `_source/videos.py`, 유튜브 영상 1편 = 1쪽), `sitemap-video.xml`: 동영상 사이트맵
- `check.html`: 업무 자가진단(원본 `_source/check_page.py`, 답변 저장·전송 없음)
- `assets/og/`: 쪽별 공유 이미지(`_source/og.py`, 새 쪽 추가 시 gen → og → gen 순서)
- 사이트맵 수정일: `_source/lastmod.py`가 본문이 바뀐 쪽만 갱신하고 `_source/lastmod.json`에 기록. 이 파일도 함께 커밋
- `llms.txt`, `sitemap.xml`, `robots.txt`
- `_source/`: 페이지 생성 스크립트 (`python3 _source/gen.py <출력폴더>`)

## 방문 통계

- 구글 애널리틱스(GA4) 측정 ID `G-CKT65QMS1H`, 원본 `_source/stats.js` → 생성 시 `assets/stats.js`로 복사
- 수집 항목: 페이지 조회, 본문 항목별 읽은 시간(`content_read`), 실제 체류 단계(`stay_reached`), 펼친 질문(`faq_open`), 문의 클릭(`contact_click`), 링크 공유(`share_click`), 유튜브 이동(`video_click`), 본문 영상 재생(`video_play`), 자가진단 결과 보기(`check_done`, 답변 내용 제외)
- 광고 신호 미사용, 페이지 하단 '통계 수집 거부' 버튼 제공

© 2026 ACNS Corporation. All rights reserved.
