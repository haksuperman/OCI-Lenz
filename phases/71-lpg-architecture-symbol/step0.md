# LPG 아키텍처 심볼 정정
입력: AGENTS/프로젝트 문서/Draw.io·OCI 스킬, 사용자 공식 Local VCN Peering 그림, OCI Library entry 30과 현재 LPG 구현.
인터페이스: LPG icon → 공식 아키텍처 그림에서 사용한 라우팅 glyph의 native vector cells → 기존 54×54 배치로 Draw.io/PNG 재렌더링.
범위: 콘솔용 purple SVG 대신 청록색 원형 화살표 심볼, 정확한 출처/표현과 원래 LPG kind/VCN/관계 유지, 불필요 SVG/패키징 제거.
AC: 공식 native 매핑 테스트 선작성, 전체 테스트/기존 실제 스냅샷 재렌더링/같은 배치 재사용/색상·편집성·클리핑 검증.
금지: OCI 재조회, DRG 리소스로 변환, 실제 리소스 좌표 변경·AI 재배치, 고객 자료 공개/자동 commit/push.

추가: 연결선 자체의 중앙 라벨 Local Peering, 배경으로 선 가림, 양방향 중복 문구 제거. canonical 관계 검증은 유지한다.
