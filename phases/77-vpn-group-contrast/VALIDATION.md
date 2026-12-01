# 검증 기록

- 기존 투명 배경/옅은 테두리 회귀 테스트 실패 확인 후 스타일만 변경했다.
- Oracle Redwood Brand Style Guide 14쪽의 Neutral 30 #F1EFED / Slate 100 #697778을 선택했다. 공식 VPN 필수 팔레트가 아닌 프로젝트 적용이다. PDF 전체 fetch는 크기 제한으로 실패했으며 공식 도메인의 검색 색인에 노출된 팔레트 값을 확인했다.
- VPN 테스트 10개 및 전체 488개 통과. phase/harness --check와 git diff --check 통과.
- 실제 저장 배치로 `~/oci-lenz-private/test-environment/diagrams-vpn-contrast-20261201/`에 재렌더했다. VPN 배경 2개·공식 자물쇠 2개, 흰색 터널 카드와 이름/IP 유지. placements/routes 불변, XML 재생 일치, PNG CRC 확인. OCI/AI 호출 0회.
- 가상 전체/상세 Draw.io와 PNG는 `~/oci-lenz-validation/vpn-contrast-20261201/`에 생성했다. 실제 마스킹 PNG에서 배경과 흰색 자식 카드의 대비, 제목 심볼·라벨·경계의 잘림 여부 확인.
- 전체 배치의 기존 통로/분기/여백 검토 항목은 유지한다. 이번 변경은 배치 품질 수정이 아니다.
- 고객 자료는 저장소 밖에만 보관하고 커밋·푸시는 수행하지 않았다.
