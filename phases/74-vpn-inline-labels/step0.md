# VPN 선 위 라벨과 중립 컨테이너
입력: AGENTS/HARNESS/PRD/ARCHITECTURE/ADR, Draw.io/OCI 스킬, VPN 관계 모델·draw/architecture·native 라벨 검증.
인터페이스: 관측 ipsec.cpe_id → 기존 CPE 연결선의 편집 가능한 Site-to-Site VPN 라벨; ipsec 컨테이너만 회백색으로 변경.
범위: 기본/상세 페이지, 라벨 중복/변조 거부, 실제 터널 부모/이름/IP·증거·좌표 유지, 가상 및 기존 실제 저장 배치 PNG 재렌더.
AC: 변경 전 테스트 실패 확인, 원래 CPE 관계/증거 검증, 잘못된 라벨/끝점/다른 관계 투영 거부, 전체 테스트 및 PNG 시각 점검.
금지: CPE 없는 관계 생성, 터널 수 고정/통신 도달성 추측, FastConnect 색상 변경, 기존 좌표 이동, OCI 재조회·고객 정보 공개·자동 커밋/푸시.
