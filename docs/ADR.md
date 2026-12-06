<a name="decisions"></a>
# 설계 결정

**한국어** · [English](en/ADR.md)

아래는 번호별 결정의 한국어 요약입니다. 당시 대안, 제약과 세부 구현 근거는 같은 번호의 [영문 상세 기록](en/ADR.md)을 참고하세요.

<a name="001--codex-harness"></a>
## 001 — Codex 개발 하네스

작업은 phase와 step으로 나누고, Codex 실행 결과와 독립 AC를 함께 검증합니다. [영문 상세 기록](en/ADR.md#001--codex-harness)

<a name="002--acceptance-and-privacy"></a>
## 002 — 수용 기준과 개인정보 보호

업무 수행 근거와 공개 전 데이터 검사를 분리합니다. 고객 자료는 저장소 밖에 둡니다. [영문 상세 기록](en/ADR.md#002--acceptance-and-privacy)

<a name="003--drawio-skill-and-oci-collection"></a>
## 003 — Draw.io 스킬과 OCI 수집

공식 Draw.io 스킬과 공식 OCI 아이콘을 사용하고, OCI 수집은 명시 범위의 읽기 전용 SDK API로 제한합니다. [영문 상세 기록](en/ADR.md#003--drawio-skill-and-oci-collection)

<a name="004--operational-labels-and-publication"></a>
## 004 — 운영 라벨과 공개 범위

운영 파일에는 실제 이름과 관측 IP를 표시합니다. 공개 예제는 독립 가상 데이터만 사용합니다. [영문 상세 기록](en/ADR.md#004--operational-labels-and-publication)

<a name="005--model-owned-architecture-and-user-authentication"></a>
## 005 — AI 배치와 사용자 인증

사용자가 직접 Codex 또는 OpenAI를 인증합니다. AI에는 별칭 장면만 전달하고 실제 라벨은 로컬에서 적용합니다. [영문 상세 기록](en/ADR.md#005--model-owned-architecture-and-user-authentication)

<a name="006--compartment-only-collection-scope"></a>
## 006 — 컴파트먼트 기준 수집

컴파트먼트 조합을 명시합니다. VCN 필터와 자동 탐색을 제거하고 API 관계는 합친 뒤 해석합니다. [영문 상세 기록](en/ADR.md#006--compartment-only-collection-scope)

<a name="007--one-public-generation-path"></a>
## 007 — 공통 생성 경로

공개 렌더러를 아키텍처 하나로 통합합니다. VCN별 페이지는 이후 파일명·구성도 페이지 결정에서 제거했습니다. [영문 상세 기록](en/ADR.md#007--one-public-generation-path)

<a name="008--current-layout-protocol-and-examples"></a>
## 008 — 저장 배치와 가상 예제

버전 3 계획은 인벤토리와 라벨 크기 서명에 묶습니다. 공개 예제는 가상 스냅샷을 사용합니다. [영문 상세 기록](en/ADR.md#008--current-layout-protocol-and-examples)

<a name="009--evidence-based-drg-and-peering-expansion"></a>
## 009 — DRG와 Peering 근거

Attachment와 `peer_id`는 정확한 API 근거로 보존합니다. 미확인 대상을 임의 연결하지 않습니다. [영문 상세 기록](en/ADR.md#009--evidence-based-drg-and-peering-expansion)

<a name="010--base-db-system-captions"></a>
## 010 — Base DB System 라벨

관측된 클라이언트 Node IP를 소속 System에 표시합니다. Node의 실제 대상 정보는 보존합니다. [영문 상세 기록](en/ADR.md#010--base-db-system-captions)

<a name="011--ipsec-metadata-without-configuration-secrets"></a>
## 011 — IPSec 메타데이터 보호

IPSec 연결과 터널의 최소 네트워크 정보만 수집합니다. PSK 및 장비 설정은 제외합니다. [영문 상세 기록](en/ADR.md#011--ipsec-metadata-without-configuration-secrets)

<a name="012--network-alignment-and-crossing-aware-connectors"></a>
## 012 — 네트워크 정렬과 교차 회피

드로잉의 안정된 지리와 직각 연결선을 유지하고 관측 가능한 교차·겹침을 별도로 측정합니다. [영문 상세 기록](en/ADR.md#012--network-alignment-and-crossing-aware-connectors)

<a name="013--drg-centered-directional-convention"></a>
## 013 — DRG 중심 방향

VCN을 왼쪽, VPN을 오른쪽, RPC를 위쪽에 배치하는 표현을 사용합니다. [영문 상세 기록](en/ADR.md#013--drg-centered-directional-convention)

<a name="014--drg-attachment-backdrops-without-api-reparenting"></a>
## 014 — DRG Attachment의 초기 표현

API 부모를 유지하며 Attachment의 시각적 표현을 검토했습니다. 현재 직접 연결 표현은 015를 참고하세요. [영문 상세 기록](en/ADR.md#014--drg-attachment-backdrops-without-api-reparenting)

<a name="015--attachment-free-diagram-projection-supersedes-013014-display-details"></a>
## 015 — Attachment 도형 없이 직접 연결

Attachment 도형·이름·프레임을 빼고 실제 DRG와 대상 사이에 연결합니다. 원래 Attachment 근거는 XML에 남깁니다. [영문 상세 기록](en/ADR.md#015--attachment-free-diagram-projection-supersedes-013014-display-details)

<a name="016--api-owned-ipsec-tunnel-containment"></a>
## 016 — IPSec 터널 소속

요청 범위로 확인된 터널을 실제 VPN 컨테이너에 넣습니다. DRG와 CPE는 밖에 둡니다. [영문 상세 기록](en/ADR.md#016--api-owned-ipsec-tunnel-containment)

<a name="017--fastconnect-fields-and-official-glyph-provenance"></a>
## 017 — FastConnect와 공식 심벌

VC의 DRG 및 물리 매핑 관계만 사용하며 공식 FastConnect SVG를 재사용합니다. [영문 상세 기록](en/ADR.md#017--fastconnect-fields-and-official-glyph-provenance)

<a name="018--objective-overview-quality-and-best-so-far-revisions"></a>
## 018 — 구성도 품질과 수정본 채택

같은 장면 후보에 계량 점수를 적용하고 개선이 확인된 수정본만 채택합니다. [영문 상세 기록](en/ADR.md#018--objective-overview-quality-and-best-so-far-revisions)

<a name="019--normal-arrow-approaches-and-observed-lb-addresses"></a>
## 019 — 정상 화살표 진입과 LB 주소

실제 심벌의 접점을 사용하고 LB 대표 주소는 관측된 공개·비공개 IP에서 선택합니다. [영문 상세 기록](en/ADR.md#019--normal-arrow-approaches-and-observed-lb-addresses)

<a name="020--content-aware-composition-rather-than-post-render-repacking"></a>
## 020 — 콘텐츠 기준 배치

자식과 제목의 측정 크기를 모델에 전달합니다. 렌더링 이후에 배치를 임의 재배치하지 않습니다. [영문 상세 기록](en/ADR.md#020--content-aware-composition-rather-than-post-render-repacking)

<a name="021--enforce-painted-connector-axes-on-fresh-generation"></a>
## 021 — 새 배치의 연결 축 검증

새 배치에서 아이콘의 실제 접점 축과 경로를 검사합니다. 저장된 좌표는 그대로 재생합니다. [영문 상세 기록](en/ADR.md#021--enforce-painted-connector-axes-on-fresh-generation)

<a name="022--scoped-mysql-autonomous-and-exadata-service-infrastructure"></a>
## 022 — MySQL·Autonomous·Exadata 수집

지정 범위에서 DB 인프라와 정확한 부모·네트워크 메타데이터만 읽습니다. 인증정보와 데이터는 제외합니다. [영문 상세 기록](en/ADR.md#022--scoped-mysql-autonomous-and-exadata-service-infrastructure)

<a name="023--apply-conflict-routing-to-database-ownership-edges"></a>
## 023 — DB 소속 연결의 충돌 회피

DB 연결도 공통 충돌 회피와 접속 면 선택을 사용합니다. API 대상은 유지합니다. [영문 상세 기록](en/ADR.md#023--apply-conflict-routing-to-database-ownership-edges)

<a name="024--scoped-nlb-with-explicit-backend-targets"></a>
## 024 — 명시된 NLB 대상

응답의 등록 대상 OCID와 관측 주소를 우선 사용합니다. 지원되는 LB/NLB 메타데이터를 읽기 전용으로 수집합니다. [영문 상세 기록](en/ADR.md#024--scoped-nlb-with-explicit-backend-targets)

<a name="025--regional-waf-outside-subnet-with-explicit-protection-direction"></a>
## 025 — Regional WAF 보호 방향

WAF는 Subnet 밖에 두고 API가 지시한 보호 대상 LB로 연결합니다. [영문 상세 기록](en/ADR.md#025--regional-waf-outside-subnet-with-explicit-protection-direction)

<a name="026--evidence-limited-edge-waf-origin-support"></a>
## 026 — Edge WAF Origin 근거

기본 및 선택된 그룹의 Origin만 보존합니다. 유일한 공개 관측 IP로 연결하거나 미확인 태그를 표현합니다. [영문 상세 기록](en/ADR.md#026--evidence-limited-edge-waf-origin-support)

<a name="027--common-readable-connection-corridors"></a>
## 027 — 공통 연결 통로

같은 부모 분기와 실제 장애물을 고려하며 특정 서비스 유형에만 가독성 규칙을 제한하지 않습니다. [영문 상세 기록](en/ADR.md#027--common-readable-connection-corridors)

<a name="028--backend-owned-annotations-instead-of-floating-unknown-targets"></a>
## 028 — Backend Set 상태 표시

정상 빈 목록과 조회 실패를 구분합니다. 미확인 상태는 Backend Set 또는 실제 등록 태그 가까이에 표시합니다. [영문 상세 기록](en/ADR.md#028--backend-owned-annotations-instead-of-floating-unknown-targets)

<a name="029--prefer-short-readable-paths-with-explicit-independent-crossovers"></a>
## 029 — 짧은 경로와 점프 아치

안전한 독립 교차를 점프 아치로 표기하고, 모호한 교차와 침범을 별도로 평가합니다. [영문 상세 기록](en/ADR.md#029--prefer-short-readable-paths-with-explicit-independent-crossovers)

<a name="030--scoped-managed-data-services-without-data-plane-access"></a>
## 030 — 관리형 데이터 서비스의 조회 범위

관리형 Cache, PostgreSQL, OpenSearch의 네트워크·상태 메타데이터만 읽고 데이터 영역에는 접속하지 않습니다. [영문 상세 기록](en/ADR.md#030--scoped-managed-data-services-without-data-plane-access)

<a name="031--official-cache-symbol-reuse-and-regional-nosql-inventory"></a>
## 031 — Cache·NoSQL 공식 심벌

Oracle NoSQL 심벌을 Cache에도 재사용합니다. `nosql_table`은 컴파트먼트 밖의 자식으로 추정하지 않습니다. [영문 상세 기록](en/ADR.md#031--official-cache-symbol-reuse-and-regional-nosql-inventory)

<a name="032--regional-storage-and-developer-metadata-without-guessed-flows"></a>
## 032 — 지역 스토리지와 DevOps

버킷·OCIR·DevOps는 컴파트먼트 소속을 표시합니다. 객체, 이미지, 코드, 변수와 추정 실행 흐름을 제외합니다. [영문 상세 기록](en/ADR.md#032--regional-storage-and-developer-metadata-without-guessed-flows)

<a name="033--goldengate-endpoint-placement-without-inferred-replication"></a>
## 033 — GoldenGate Endpoint 배치

관측된 고객 VCN의 Private Endpoint를 기준으로 배치합니다. 복제 원본과 대상은 추정하지 않습니다. [영문 상세 기록](en/ADR.md#033--goldengate-endpoint-placement-without-inferred-replication)

<a name="034--application-services-without-data-plane-inference"></a>
## 034 — 애플리케이션 서비스 호출 범위

File Storage, Functions, API Gateway의 관리 메타데이터와 설정된 관계만 읽습니다. [영문 상세 기록](en/ADR.md#034--application-services-without-data-plane-inference)

<a name="035--nlb-target-identity-before-owned-unresolved-registration-display"></a>
## 035 — NLB 등록 대상을 위한 제한적 보완 조회

관측 등록 ID가 정확하고 주소가 없을 때 범위 내 읽기 전용 조회를 적용합니다. 미해결 등록은 IP 태그에 남깁니다. [영문 상세 기록](en/ADR.md#035--nlb-target-identity-before-owned-unresolved-registration-display)

<a name="036--shared-configured-backend-relationships-for-lb-and-nlb"></a>
## 036 — LB와 NLB 설정 관계 공통화

공통 주소 매칭 규칙으로 유일한 관측 대상을 연결하며 NLB의 정확한 ID 근거는 우선 보존합니다. [영문 상세 기록](en/ADR.md#036--shared-configured-backend-relationships-for-lb-and-nlb)

<a name="037--readable-arrows-before-compact-canvas"></a>
## 037 — 압축보다 화살표 가독성

별도 진입 구간과 연결 통로를 확보합니다. 필요한 공간은 카드 크기 확대와 구분합니다. [영문 상세 기록](en/ADR.md#037--readable-arrows-before-compact-canvas)

<a name="038--crop-unused-borders-without-undoing-readable-arrows"></a>
## 038 — 연결 통로를 보존한 여백 축소

실제 자식 영역과 경로를 기준으로 프레임의 남는 바깥 여백을 줄입니다. 내부 분기 구조는 유지합니다. [영문 상세 기록](en/ADR.md#038--crop-unused-borders-without-undoing-readable-arrows)

<a name="039--oke-network-endpoint-not-an-invented-control-plane-deployment"></a>
## 039 — OKE API Endpoint 표현

관측 Endpoint의 위치만 표시합니다. 관리 Control Plane VM과 클러스터 내부 리소스를 생성하지 않습니다. [영문 상세 기록](en/ADR.md#039--oke-network-endpoint-not-an-invented-control-plane-deployment)

<a name="040--pod-subnet-role-badge-without-invented-deployment-boundaries"></a>
## 040 — 근거 기반 OKE Pods 배지

실제로 일치하는 Pod Subnet에만 편집 가능한 배지를 적용합니다. 소속과 CIDR은 보존합니다. [영문 상세 기록](en/ADR.md#040--pod-subnet-role-badge-without-invented-deployment-boundaries)

<a name="041--foreign-rpc-region-references-without-scope-expansion"></a>
## 041 — 범위 밖 RPC 리전 참조

근거 있는 상대 리전은 외부 프레임에 표현합니다. 실제 외부 VCN·DRG를 자동 조회하거나 추정하지 않습니다. [영문 상세 기록](en/ADR.md#041--foreign-rpc-region-references-without-scope-expansion)

<a name="042--architecture-lpg-art-and-bounded-glyph-side-alignment"></a>
## 042 — LPG 공식 아이콘과 접점 정렬

Oracle 참조 그림의 라우팅 심벌을 사용하고 작은 측면 접점 차이를 보정합니다. API 근거는 유지합니다. [영문 상세 기록](en/ADR.md#042--architecture-lpg-art-and-bounded-glyph-side-alignment)

<a name="043--gateway-symbols-straddle-the-real-vcn-boundary"></a>
## 043 — VCN 경계에 도킹하는 게이트웨이

관측 소속이 있는 IGW·NAT·Service Gateway만 실제 VCN 경계에 배치합니다. 바깥 영역도 컴파트먼트 경계를 준수합니다. [영문 상세 기록](en/ADR.md#043--gateway-symbols-straddle-the-real-vcn-boundary)

## 외부 네트워크 연결과 내부 백엔드 흐름 분리

VCN 외부의 DRG·LPG/RPC Peering·VPN·FastConnect 연결에는 수평·수직 꺾임을
허용한다. 직선을 만들기 위해 VCN 전체를 옮기거나 외부 아이콘의 행·중심축을
일치시키지 않는다. DRG의 기존 방향·실제 부모·API 관계, 통로, 글자/리소스
침범·사선·모호한 교차 검증은 유지한다. LB→Backend Set→Backend의 내부
분기·도착 구조는 유지하며 여백 개선으로 내부 꺾임·우회가 늘면 거부한다.
외부 꺾임 증가는 전체 측정 품질이 개선될 때 허용한다. 기존 저장 배치는 자동
재배열하지 않으며 새 규칙을 배치에 반영하려면 AI로 새 배치를 생성한다.

품질 보고서 v7은 전체 선 지표와 `internal_edge_bends`/`internal_route_detour_ratio`를 함께 기록한다. v6 보고서 비교는 기존 전체 선 보호를 유지하고 서로 다른 버전은 비교하지 않는다. 커넥터 규칙 v3은 외부 네트워크의 강제 행 정렬을 제외하며 v1/v2 저장 배치의 좌표도 그대로 재생한다.

## VPN 표기 일관성

VPN–CPE의 관측 `cpe_id` 연결선에는 편집 가능한 `Site-to-Site VPN` 라벨을
선 중앙에 얹는다. VPN당 한 번 표시하고 터널별로 반복하지 않는다. 실제
VPN 이름과 수집된 터널 이름/IP·부모는 유지한다. VPN 컨테이너는 리전과
조화되는 회백색(#F7F6F3)·회색 테두리(#C8C5C0)를 쓰며 FastConnect는 유지한다.
이 스타일은 Oracle 공식 VPN 예시의 선 위 표기 방식을 참고한 프로젝트 디자인이며
Oracle이 규정한 공식 색상이라는 뜻은 아니다. 좌표/장면 서명을 바꾸지 않는다.

근거: https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/overviewIPsec.htm
원래 source/target/cpe_id/증거를 확인하는 표시 투영만 허용하며 리소스나 통신선을 새로 만들지 않는다.

## VPN 프레임의 시각적 계층

VPN 프레임은 각진 회색 외곽과 옅은 회색 배경, 기존 굵은 IPSec VPN/리소스명 제목으로 표시한다. 자식 터널은 흰색 사각 카드로 표현한다. VCN/Subnet의 주황 점선, FastConnect 스타일, API 부모와 관계는 바꾸지 않는다. 새 AI/진단 배치에서 가로 쌍 정렬을 우선하되 실제 개수와 통로가 우선이고 저장 좌표는 유지한다. 공식 VPN 박스 아이콘이 아니라 OCI 예시의 디자인 언어를 반영한 프로젝트 프레임이다.

## VPN 공식 심볼 중심 표현

VPN 프레임의 배경을 없애고 옅은 회색 점선으로 약화한다. 실제 VPN 제목 왼쪽에는 공식 Toolkit 항목 211의 lock SVG만 추출해 표시한다. 원본 샘플 선과 캡션은 관계로 취급하지 않는다. 심볼은 실제 VPN 부모의 native 장식으로 보존하며 헤더 폭/높이, routing/quality 장애물, 소속/잘림을 검증한다. 변경된 헤더 공간은 새 장면 서명/AI 배치에 반영한다. 사용자 저장 배치를 자동 수정하지 않는다.

## VPN 내부 포함 관계 대비

투명 배경으로 내부 터널 소속이 약해져 Oracle Redwood Neutral 30 #F1EFED 배경과 Slate 100 #697778 점선(0.8px)을 적용한다. 내부 터널의 흰색·공식 심볼·기존 좌표와 경로를 유지하며 새 AI/OCI 호출 없이 재렌더한다. 출처: https://www.oracle.com/a/ocom/docs/oracle-brand-guidelines.pdf#page=14 . 공식 VPN 전용 팔레트라는 주장은 하지 않는다.

## VPN 세로 배치 복원과 배경 보정

사용자 요구는 한 VPN 안에 터널이 위아래로 있는 구조이다. 이전 가로 우선 제안/구현을 취소하고 AI·스킬·진단 seed·새 배치 v4 검증에서 한 세로 열(중심 X 허용오차 8px)을 적용한다. 배경은 리전과 같은 #F7F6F3으로 바꾸고 기존 테두리·공식 심볼·흰색 터널 카드는 유지한다. 실제 결과는 다른 모든 리소스/프레임 위치를 고정한 범위 제한 AI 보정으로 VPN/터널만 수정한다. 기존 파일을 자동 이식/덮어쓰기하지 않고 별도 산출물로 생성한다.

## 복수 리전과 복수 컴파트먼트의 명시적 조합

단일 리전 스냅샷과 렌더 경로를 유지하며 반복 지역 인수만 허용한다. 선택 조합을 SDK로 각각 수집하고 global OCID로 병합해 연결을 해석한다. 리전은 실제 배포/조회 맥락, 컴파트먼트는 전역 소속으로 구분하며 `(region, compartment)`는 표시 프레임의 식별자다. 지역이 없는 복수 리전 리소스나 서로 다른 지역의 같은 OCID를 조용히 덮어쓰지 않는다. 자동 전체 탐색·타 리전 보완 API·새 IAM 정책은 도입하지 않는다.

## 생성 파일명과 아키텍처 페이지

Draw.io와 본문 PNG의 파일명에 테넌시명과 PC의 현지 생성일을 사용한다.
표준 파일명은 `<테넌시명>_architecture_<YYYYMMDD>`다. 콘솔 이름이 없으면
`unknown-tenancy`, 공유 모드에서는 `redacted-tenancy`를 사용한다. 구성도는 한
장과 편집 가능한 정보 부록을 제공한다. 이전 버전의 저장 배치에서도 일치하는
overview를 사용할 수 있다.
