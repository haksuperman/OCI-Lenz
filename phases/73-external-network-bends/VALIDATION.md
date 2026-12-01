# 검증 기록

- 변경 전 작성한 회귀 테스트에서 외부 강제 행/축/fanout 정렬과 전체 꺾임 거부를 확인한 뒤 구현했다.
- 전체 단위 테스트 478개 통과. phase 73 및 harness `--check`, `git diff --check` 통과.
- 외부 네트워크는 실제 종류로 분류하며 모르는 피어도 알려진 RPC/LPG 쪽을 근거로 분류한다. LB와 미확인 백엔드는 외부 예외가 아니다.
- 내부 꺾임/우회 보호, 사선·리소스/제목 침범·화살촉 혼잡 증가 거부, 실제 native 경로의 내부/외부 지표 분리를 검증했다.
- 가상 fastconnect/ipsec-vpn/remote-regions/network-peering의 편집 가능한 Draw.io 및 PNG 생성. 모든 사선·강제 glyph-row 오류 0. 진단용 seed의 교차/간격/정렬 잔여 문제는 needs_review로 유지하며 AI 디자인 합격으로 해석하지 않는다.
- 이전 실제 저장 배치는 새 코드로 재생해 XML이 바이트 단위로 동일함을 확인했다. 기존 배치의 자동 재정렬은 없다.
- 산출물은 저장소 외부 `~/oci-lenz-validation/external-network-bends-20261201/`에 보관한다. 실제 스냅샷은 재조회하지 않는다.
- 기존 VPN/Remote Peering 포함 실제 스냅샷으로 AI 배치를 새로 생성했다(형상 보정 1회, 총 2회 시도, 시각 재검토 라운드 0). 저장소 밖 `~/oci-lenz-private/test-environment/diagrams-external-network-bends-20261201/`에 Draw.io/architecture.png/coverage/validation/저장 배치 보관.
- 실제 PNG 3460×2150 및 정보 페이지 PNG의 전체 CRC/메타데이터 검증 통과. 동일 저장 배치 XML 재생 결과 일치, API 관계 검증 통과, OCI 호출 0회.
- 실제 외부 연결 중 5개가 직각 꺾임을 사용한다. 사선·리소스 침범·제목 침범·모호한 교차·선 겹침 모두 0. VCN 위쪽 기준과 외부 연결 통로 및 아이콘/라벨의 잘림·누락 여부를 마스킹 미리보기에서 점검했다.
- 최종 품질은 `needs_review`: 일부 `connector_clearance_shortfall`/`fanout_row_obstructions`가 남는다. 모든 배치가 완벽하다는 의미로 보고하지 않는다. 기존 내부 분기/라우팅 구현은 변경하지 않았다.
- 커밋·푸시는 수행하지 않았다.
