# 검증 기록

- 선작성 테스트에서 기존 파란색 컨테이너/라벨 부재 실패를 확인한 후 구현했다.
- VPN/LPG 관련 12개 테스트 및 전체 483개 테스트 통과. harness/phase --check와 git diff --check 통과.
- 기본·VCN 상세 페이지의 native 연결선 라벨, 원본 스냅샷 불변, 터널 부모 보존, 라벨/끝점/관계 변조 거부, CPE 참조 없는 경우 새 라벨/관계 미생성을 검증했다.
- 가상 FastConnect+VPN 스냅샷의 전체/상세 Draw.io와 PNG 생성 및 시각 점검. VPN은 중립 회백색, FastConnect 컨테이너는 기존 색상 유지.
- 기존 실제 스냅샷과 저장 배치를 재사용해 `~/oci-lenz-private/test-environment/diagrams-vpn-inline-20261201/`에 산출물 생성. OCI 호출/AI 호출 0회. 실제 VPN 2개에 CPE 선 위 라벨 각각 1회 표시.
- 원래 placements/routes 동일, 새 스타일 XML 재생 일치. 실제 PNG 3460×2150 및 정보 페이지 PNG의 CRC/불필요한 메타데이터 부재 검증 통과. 마스킹 미리보기로 라벨·컨테이너·아이콘 잘림을 확인했다.
- 사선/리소스·제목 침범/모호한 교차/선 겹침 0. 기존 connector_clearance_shortfall/fanout_row_obstructions 때문에 전체 품질은 needs_review로 유지한다.
- 고객 자료는 저장소 밖에만 저장했다. 커밋·푸시 미수행.
