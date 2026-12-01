# 검증 기록

- 선작성 회귀 테스트 3개 실패 확인 후 프레임/터널 스타일 및 새 진단 배치를 구현했다. 기존 VPN 테스트의 rounded=1 기대는 이번 요구에 맞춰 rounded=0으로 변경했다.
- 전체 테스트 485개 통과. phase/harness --check 및 git diff --check 통과.
- 실제 스냅샷은 기존 저장 배치로 `~/oci-lenz-private/test-environment/diagrams-vpn-frame-20261201/`에 재렌더했다. 원래 placements/routes 일치, 새 XML 재생 일치, VPN 라벨 2개 및 canonical 관계 검증 통과. OCI·AI 호출 0회.
- 마스킹 PNG에서 각진 옅은 회색 VPN 프레임, 흰색 사각 터널, 실제 이름·IP의 native 라벨과 기존 연결 구조 유지 확인. 운영용 PNG는 실명/IP를 유지하며 프리뷰만 마스킹했다.
- 실제 배치의 사선·제목/리소스 침범·모호한 교차·선 겹침 0. 기존 통로/분기 간격 때문에 needs_review를 유지한다.
- 가상 FastConnect/VPN 전체·상세 Draw.io·PNG는 `~/oci-lenz-validation/vpn-frame-20261201/`에 생성했다. 터널 두 개가 가로로 정렬되고 다른 리소스 스타일은 유지한다. 진단 seed의 CPE 선 위 라벨이 VPN 제목에 가까운 사례는 추가 검토 대상으로 기록하며 AI 시각 합격으로 주장하지 않는다. 저장 배치에는 가로 재배치를 강제하지 않는다.
- 공식 VPN 박스 아이콘이 아닌 프로젝트 프레임이다. 고객 자료는 저장소 밖에만 보관, 커밋·푸시 미수행.
