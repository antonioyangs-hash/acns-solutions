# ACNS 제품·키워드 랜딩 페이지 (17개)

## 1. 구성

| 구분 | 수량 | 경로 | 역할 |
| --- | --- | --- | --- |
| 허브 | 1 | `index.html` | 8개 제품 + 8개 업무 가이드 목록 |
| 제품 랜딩 | 8 | `products/*.html` | 제품명 검색 대응 · 정의문·수치·기능·사례·FAQ |
| 키워드 랜딩 | 8 | `keywords/*.html` | 업무 질문 검색 대응 · 결론→배경→절차→선택 기준→제품 |
| AI용 요약 | 1 | `llms.txt` | AI가 읽는 사이트 요약(제품 정의문 + 링크) |
| 검색엔진용 | 2 | `sitemap.xml`, `robots.txt` | 색인 요청 · AI 크롤러 허용 |
| 원본 스크립트 | 2 | `_source/` | 문구 수정 후 재생성용 (`python3 gen.py 출력폴더`) |

## 2. 게시 방법 (홈페이지 담당자용)

1. GitHub 공개 저장소 `acns-solutions` 생성 → 폴더 내용 업로드(`_source/`, `README.md` 제외) → Settings > Pages > main 브랜치 / root 선택
    - 게시 주소: https://antonioyangs-hash.github.io/acns-solutions/
2. 상세 자료는 acns.co.kr 제품 페이지로 연결됨 (Docu AI·R2는 홈페이지 상세 페이지가 없어 라인업 페이지로 연결)
3. `llms.txt`는 acns.co.kr 최상위(`/llms.txt`)에도 복사 권장
4. 구글 서치콘솔·네이버 서치어드바이저에 `https://antonioyangs-hash.github.io/acns-solutions/sitemap.xml` 제출
5. 홈페이지 메인 라인업 6종 → 8종(Docu AI·Docu R2 추가) + 각 제품 링크 연결

- 주소가 다르면 `_source/data.py`의 `BASE` 한 줄만 바꾸고 재생성

## 3. 유튜브 연결 규칙

| 위치 | 넣을 내용 |
| --- | --- |
| 설명란 1~2줄 | 제품 한 줄 정의문 + 제품 랜딩 주소 |
| 설명란 3줄 | 관련 키워드 랜딩 주소 |
| 고정 댓글 | 도입 문의 주소 |

## 4. 게시 전 확인 필요

- 고객사명 웹 게시 동의 (소개서 기재 기관: 6개 은행, 지식재산처, 근로복지공단 등)
- 시험·실측 수치의 조건 문구 유지 여부
- 도입 문의 주소(`support.html?type=sales`) 정상 동작

## 5. 추후 과제: 회사 도메인 연결 (보류)

- 현재: GitHub Pages 기본 주소로 운영
- 추후: IT 부서 협의 후 DNS 설정으로 `solutions.acns.co.kr` 연결
- 연결 시 할 일
    - `_source/data.py`의 `BASE`를 새 주소로 변경 → 재생성·재업로드
    - 저장소 Settings > Pages > Custom domain 입력
    - 서치콘솔·서치어드바이저에 새 주소 사이트맵 재제출
