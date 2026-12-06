# 명시적 복수 리전 수집과 한 장 출력
입력: AGENTS/HARNESS/PRD/ARCHITECTURE/ADR, OCI Draw.io 스킬, CLI/collector/snapshot/scene/native 검증/remote peer/grouping/테스트.
인터페이스: 반복 --region 및 --compartment-id → 중복 제거한 선택 조합만 읽기 전용 수집 → 리전별 소속을 보존한 통합 snapshot/coverage → 한 장의 리전 프레임/Draw.io/PNG.
범위: 단일 리전 호환, 리전별 공유 컴파트먼트 시각적 구분, 실 RPC 연결과 미조회/외부 참조 구별, region/parent 검증, 상세 페이지·명시 그룹·재생·익명화, 가상 샘플.
AC: 선작성 테스트 실패 후 구현, API 호출 조합·중복 제거·실패/0건·같은 IP 분리·변조/ID 충돌 거부, 전체 회귀, CLI 가상 Draw.io/PNG 및 AI 배치/동일 재생 검증.
금지: 모든 리전/컴파트먼트 자동 탐색·범위 확대, 실 고객 OCI 조회, 신규 IAM 권한/정책 변경, 리소스 소속/서비스 그룹 추측, 고객 데이터 공개 및 자동 커밋·푸시.
