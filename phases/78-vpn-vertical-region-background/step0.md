# VPN 세로 배치와 리전 배경
입력: AGENTS/HARNESS/PRD/ARCHITECTURE/ADR 및 OCI/Draw.io 스킬, VPN frame/seed/AI/검증, 기존 로컬 snapshot/AI 배치.
인터페이스: 실제 VPN 자식 → 한 열 세로 배치(v4 중심X±8px) + 리전 배경 #F7F6F3.
범위: 기존 가로 우선 규칙 제거, 사용자 요청 범위의 VPN/터널만 AI 위치 보정, 나머지 모든 좌표 고정. v1~v3 저장 배치 자동 재배열 금지.
AC: 선작성 실패, 전체 테스트, 실제 결과 파일/PNG 생성 및 마스킹 검토, VPN 이외 좌표 일치 확인.
금지: OCI 재조회, 리소스/관계/부모 변경, 전체 구성도 임의 재배치, 저장 서명 강제 이식, 고객 자료 공개 및 자동 커밋/푸시.
