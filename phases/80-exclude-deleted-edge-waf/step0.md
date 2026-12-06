# 삭제 완료된 Edge WAF 정책 제외

입력 문서는 AGENTS.md, HARNESS, PRD, ARCHITECTURE, ADR, USAGE이며 대상 코드는 Edge WAF 수집, coverage 및 구성도 투영과 검증이다.
인터페이스는 collect의 snapshot/coverage와 draw의 기존 스냅샷 입력이다.
목록에서 DELETED면 상세를 호출하지 않는다. 상세에서 DELETED로 확인된 정책도 수집 대상에서 뺀다. 성공 목록의 원래 API 반환 건수와 별도로 조회 범위별 제외 건수를 기록한다.
기존 스냅샷을 그릴 때 정책과 Origin 도형 및 연결선을 제외하며 다른 상태와 서비스의 동작을 유지한다.
수용 조건은 모의 SDK 및 기존 스냅샷 테스트, 전체 회귀 테스트, 하네스 구조 검사 통과다.
실 OCI 재조회, 원본 스냅샷 변경, IAM 변경, 고객 데이터 공개와 자동 커밋·푸시는 금지한다.
