# 검증 기록

- 변경 전 공식 헤더 심볼 부재/이전 프레임 스타일 테스트 실패 확인 후 구현. 공식 library.xml:211의 lock SVG만 추출하고 샘플 화살표/캡션은 제외한다. 원본 라이브러리는 수정하지 않았다.
- 전체 테스트 488개 통과. VPN 헤더 누락/잘림/잘못된 부모/원본 아트 부재 거부, 제목 폭 계산, 원본 관계와 터널 소속 유지 확인. 빈 VPN의 유일한 자식은 공식 헤더 장식이며 임의 터널을 만들지 않는다.
- phase/harness --check 및 git diff --check 통과.
- 가상 FastConnect+VPN의 전체/상세 Draw.io·PNG는 `~/oci-lenz-validation/vpn-symbol-20261201/`에 생성했다. 진단 seed는 기존 CPE inline 라벨이 헤더와 가까운 사례가 있어 디자인 합격으로 해석하지 않는다.
- 기존 실제 스냅샷을 재조회하지 않고 새 헤더 footprint로 AI 배치를 생성했다. 1회 시도, 시각 재검토 라운드 0. 산출물은 `~/oci-lenz-private/test-environment/diagrams-vpn-symbol-20261201/`에 보관한다. OCI 호출 0회.
- 실제 기본 PNG 3794×2234와 정보 페이지 PNG CRC/메타데이터 검증 통과. 동일 저장 배치 XML 재생 일치 및 관계 검증 통과. 공식 헤더 심볼 2개/배경 없는 VPN 묶음 2개 확인.
- 마스킹 PNG에서 제목 심볼, 나란한 터널 쌍, 라벨/아이콘 잘림·누락 여부 점검. 실제 사선·리소스/제목 침범·모호한 교차·선 겹침 0. connector_clearance_shortfall/fanout_row_obstructions/worst_container_whitespace_ratio 때문에 needs_review를 유지한다.
- 고객 이름/IP는 운영용 출력에 보존하고 검토용 미리보기만 마스킹했다. 고객 산출물은 저장소 밖에만 저장. 커밋·푸시 미수행.
