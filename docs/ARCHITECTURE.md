<a name="architecture"></a>
# 아키텍처

**한국어** · [English](en/ARCHITECTURE.md)

OCI-Lenz는 OCI 읽기 전용 수집 결과 또는 가상 입력을 공통 스냅샷으로 변환하고, API 근거 기반 관계 모델을 통해 Draw.io와 PNG를 생성합니다. `AGENTS.md`는 개발 규칙, `scripts/execute.py`는 단계 실행과 AC 검증, `tests/`는 회귀 검증, `phases/`는 실행 기록입니다.

<a name="implemented-application-flow"></a>
## 구현 흐름

`sample` 또는 `collect` → 최소 스냅샷 → `model.graph` → `draw` 순서입니다. Codex CLI나 OpenAI Responses API에 별칭과 라벨 크기, 공식 스킬과 가상 참고 이미지를 전달합니다. 모델은 절대 위치 사각형과 경로점을 반환합니다. 오류가 있으면 두 번까지 수정 요청합니다. `--no-ai`는 진단용 배치를 명시적으로 선택합니다.

`draw.build_document`는 실제 API 소속을 반영한 공통 XML을 만들고, `architecture.py`는 모델 좌표를 적용합니다. 본문에서 숨긴 VNIC·NSG·라우트는 XML과 편집 가능한 정보 부록에 보존합니다. `display.prepare_display`가 관측 이름, 주소와 CIDR을 로컬에서 적용합니다. 주 VNIC가 확인되면 대표 주소로 우선 사용합니다. 오래된 스냅샷은 당시 저장하지 않은 필드를 다시 수집해야 합니다. 계정과 키는 로컬에서 관리합니다.

`presentation.service_frames`는 명시한 서비스 그룹으로 여러 VCN을 표현합니다. 실제 소속 및 관계 증거는 보존합니다. `visual_review`는 마스킹한 본문과 제한된 수정안을 사용합니다. 저장 배치는 인벤토리와 라벨 크기 서명이 일치하면 다시 사용할 수 있습니다. `typography`는 유니코드 라벨 크기, 제목 높이, 부록 줄바꿈을 계산합니다. 제목과 라벨 충돌을 검사하며, Backend Set은 실제로 같은 분기의 연결만 공유합니다.

`diagnostics.environment_report`는 로컬 인증, SDK·패키지 자산, Draw.io 실행 경로를 확인합니다. `DRAWIO_BIN`과 운영체제 기본 경로를 지원합니다. `scripts/validate_scenarios.py`는 가상 입력으로 CLI, XML 재현, PNG 무결성과 파일 해시를 검사합니다. AI 평가와 구조 검증 결과는 별도로 기록합니다.

전체 구성도는 한 페이지이며 Draw.io의 두 번째 페이지는 정보 부록입니다. 본문 PNG는 `<테넌시명>_architecture_<YYYYMMDD>`라는 Draw.io 파일명과 같은 이름을 사용합니다. `information-index.png`는 부록입니다. 실제 이름이 없거나 공유 모드인 경우 각각 `unknown-tenancy`와 `redacted-tenancy`를 사용합니다. 네트워크 수집에는 DRG, LPG, RPC, IPSec, FastConnect와 API가 확인한 DRG Attachment 참조가 포함됩니다. Attachment 도형을 만들지 않고 직접 연결선에 근거를 보존합니다. 운영 파일에는 실제 이름과 주소가 남으므로 저장소 밖에 보관합니다.

<a name="objective-overview-quality"></a>
## 구성도 품질 지표

`quality.assess`는 네이티브 라벨, 관계, 배치와 연결선 직교성을 검증합니다. 교차, 중첩, 리소스나 제목 침범, 간격, 꺾임, 우회, 사용 면적과 여백을 측정합니다. 비교는 같은 장면 서명과 품질 버전에서 수행합니다. 일반 교차와 충분한 공간이 확보된 네이티브 점프 아치를 구분하며 모호한 교차는 검토 대상으로 남습니다. 측정 결과는 별칭과 수치만 기록합니다. 정보 부록의 구조는 별도로 검증합니다.

<a name="content-aware-composition-quality-version-2"></a>
## 콘텐츠 기준 배치와 여백

컨테이너는 자식, 라벨과 제목 높이에 맞춥니다. 카드와 부모 프레임의 크기, 내부 여백, 불필요한 공백, 정렬, 계층별 간격과 백엔드 흐름을 측정합니다. `composition.boundary_space`는 관측 도형과 실제 경로에 필요한 영역을 기준으로 경계 축소 후보를 제시합니다. 렌더러는 배치 좌표를 임의로 조정하지 않습니다. 기존 통로와 화살표 구조를 보존하는 변경만 품질 검토를 통과할 수 있습니다.

<a name="common-native-connector-contract"></a>
## 공통 네이티브 연결선 규칙

화살표는 실제 아이콘·캡션과 직각으로 접속하고 제목, 리소스, 다른 연결선을 피합니다. 동일 부모의 분기는 공통 구간을 사용할 수 있습니다. 교차가 안전한 경우 점프 아치로 구분하며, 시각 표현이나 공용 구간으로 인해 API 관계가 합쳐지지 않습니다. 저장 배치의 좌표는 유지하면서 최신 라우팅을 적용합니다.

<a name="db-relationship-routing"></a>
## DB 관계 연결 경로

인프라·클러스터·Node 관계는 API가 반환한 실제 부모 ID를 사용합니다. 관측된 클라이언트 IP를 소속 시스템이나 클러스터의 카드에 모아 표시할 수 있으며, 원래 Node 대상은 XML의 `ociEvidenceTarget`에 보존합니다. DB 연결선도 공통 충돌 회피와 접점 검증 대상입니다.

## Network Load Balancer

NLB는 단일 Subnet, NSG, 리스너와 Backend Set을 실제 API 필드로 보존합니다. 전용 아이콘이 없어 공식 일반 LB 아이콘을 재사용합니다. Private IP나 Instance OCID의 정확한 일치를 우선하며, 등록 IP는 같은 VCN의 유일한 관측 대상에만 연결합니다.

<a name="regional-waf-protection"></a>
## Regional WAF 보호 관계

Regional WAF는 Subnet 밖에 배치하고 `load_balancer_id`가 가리키는 LB로 화살표를 표시합니다. 대상이 범위 밖이면 미확인 상태를 유지합니다. 해당 화살표는 보호 설정을 의미합니다. Domain, IP, 이름으로 보호 대상을 추정하지 않습니다.

## Edge WAF / WAAS

선택 범위에서 `ListWaasPolicies`를 호출합니다. 목록 상태가 `DELETED`면 상세 호출을 건너뛰고, 상세에서 `DELETED`인 정책도 빼며 `excluded_deleted_count`를 별도로 기록합니다. 기존 스냅샷을 그릴 때도 삭제 정책과 Origin 관계가 빠집니다. 전역 Edge WAF의 조회 리전은 물리 배치 근거로 쓰지 않습니다. 기본 Origin과 선택된 그룹의 안전한 host/port만 보존합니다. 관측된 유일한 공개 LB/NLB 또는 Compute IP로 연결하며 나머지는 편집 가능한 미확인 태그입니다. DNS·인증서·헤더·규칙·URI 인증정보는 수집하지 않습니다. 상세 실패는 정책은 유지하고 Origin 정보가 미확인임을 기록합니다.

<a name="common-connection-readability"></a>
## 관계선 가독성

미확인 대상은 근거가 있는 출발점 가까이에 두고 동일 출발점의 분기를 같은 축으로 정렬합니다. 서로 다른 출발점을 한 분기로 표현하지 않습니다. 모델은 실제 리소스 소속과 관계를 유지하며, 배치 폭이 바뀔 때도 공통 제목·리소스 침범 검사를 적용합니다.

<a name="backend-owned-unresolved-status"></a>
## Backend Set의 미확인 상태

`backends_status`로 정상 빈 목록과 조회 불가를 구분합니다. 부정확한 LB 대상은 Set의 편집 가능한 상태 라벨에 반영합니다. 미해결 등록은 Backend Set의 주소 및 상태 라벨에 표시합니다. Backend Set이 4개 이상인 LB/NLB는 각 Set에 등록 IP를 표시합니다. 기존 빈 기록의 상태는 추가로 추론하지 않습니다. 알려진 연결의 근거와 관계는 유지합니다.

<a name="short-routes-and-explicit-line-jumps"></a>
## 짧은 연결선과 점프 아치

열린 화살표, 일관된 선폭과 안전한 직각 교차의 점프 아치를 사용합니다. 아치는 선이 연결되지 않았음을 나타냅니다. 끝점이나 꺾임, 리소스에 너무 가까운 교차는 모호한 교차로 기록합니다. 경로 길이, 꺾임, 침범과 남은 교차를 함께 검토합니다.

<a name="managed-cache-postgresql-and-opensearch"></a>
## OCI Cache·PostgreSQL·OpenSearch

선택 컴파트먼트의 List/Get 메타데이터에서 관측된 Subnet, NSG, 서비스별 Endpoint IP를 보존합니다. 대표 주소를 본문에 표시하고 기타 주소는 부록에 담습니다. PostgreSQL은 관측 Primary IP를 우선하며 연결 상세가 없으면 네트워크 응답의 주소만 사용합니다. DNS, 데이터 노드, 외부 서비스 간 연결은 임의 생성하지 않습니다.

<a name="regional-nosql-metadata-and-cache-symbol-reuse"></a>
## NoSQL 메타데이터와 Cache 심벌

캐시는 Oracle 자료에 쓰인 공식 NoSQL 심벌을 재사용합니다. NoSQL은 별도 리소스 유형이며 `ListTables`의 최소 메타데이터만 보존합니다. VCN 밖이면서 소유 컴파트먼트 안에 표시하며 IP·Subnet·게이트웨이 관계를 추론하지 않습니다. GetTable·DDL·행·인덱스·사용량·복제를 조회하지 않습니다.

<a name="regional-storage-and-developer-services"></a>
## 지역 스토리지와 개발자 서비스

Object Storage, Container Registry, DevOps는 컴파트먼트의 VCN 외부에 표시합니다. 버킷 이름과 OCID 확인 상태를 구분하며 네임스페이스 실패로 조회할 수 없는 경우를 기록합니다. DevOps 링크는 실제 프로젝트 소속만 표현합니다. 버킷·이미지·코드 내용, 실행 이력과 빌드·배포 변수는 범위 밖입니다.

<a name="goldengate-deployments"></a>
## GoldenGate 배포

관측 GoldenGate 배포 이름과 Private/Public IP, 고객 VCN Private Endpoint의 Subnet을 사용합니다. API 상세가 없으면 목록의 관측 정보를 유지하며 NSG 상태를 구분합니다. 공개 프런트엔드 Subnet을 대신 사용하지 않습니다. DB 접속 정보, 복제 설정과 소스·타깃 흐름은 수집하지 않습니다.

<a name="file-storage--functions--api-gateway"></a>
## File Storage·Functions·API Gateway

파일 시스템은 컴파트먼트에, Mount Target은 실제 Subnet에 둡니다. Export Set ID로 Export 소속을 해석합니다. Functions는 관측 Application과 Subnet/NSG를 보존합니다. 여러 Subnet은 같은 도형을 중복하지 않습니다. Gateway는 소속 Deployment를 오른쪽에 배치하고 각 Deployment의 설정 대상을 라벨에 표시합니다. HTTP는 안전한 host/port와 OCI Bucket 식별용 해시를 유지합니다. 고유 관측 주소 증거가 없는 HTTP 대상은 미확인입니다. 고객 코드·환경·클라이언트 파일 마운트·HTTP 인증정보는 조회하거나 추정하지 않습니다.

<a name="nlb-reference-enrichment-and-registered-endpoint-annotations"></a>
## NLB 등록 대상과 보완 조회

등록 ID와 IP를 보존하고, IP가 없는 정확한 대상 ID에만 범위 내 읽기 전용 보완 조회를 적용합니다. 결과는 `target_resolution_status`와 `target_resolution_stage`에 남습니다. IP가 있는 등록은 고유한 관측 대상에 연결하거나 Set 옆에 주소 태그를 표시합니다. 태그는 등록을 설명하며 실제 VM을 생성하지 않습니다.

<a name="arrow-readability-contract-v2--quality-v5"></a>
## 화살표 가독성과 연결 통로

v2는 연결 항목·분기 행 72px, 네트워크 통로 96px를 권장합니다. 서로 다른 출발점의 화살촉은 분리하고 진입 구간을 확보합니다. 코드가 측정한 가독성 개선은 의미 없는 빈 여백 증가와 구분합니다. v6 여백 보정은 기존 자식 사각형과 연결선에 필요한 공간을 보존합니다.

OKE는 `oke.py`의 네트워크 메타데이터에 따라 관측 API Endpoint를 표시합니다. Pod Subnet은 정확한 VCN과 Subnet ID가 수집된 경우 제목에 `OKE Pod Subnet` 역할을 추가합니다. Node Pool 도형이나 추정 트래픽 선은 생성하지 않습니다. `remote_regions.project`는 API 근거가 있는 미확인 RPC에만 외부 리전 표시를 부여합니다. LPG 상호 참조는 모든 근거를 보존하고 네이티브 `Local Peering` 라벨을 쌍당 한 번 표시합니다.

`gateway_boundary`는 근거가 있는 IGW·NAT·Service Gateway를 VCN 오른쪽 경계에 배치합니다. VCN 외부 쪽 도형도 실제 컴파트먼트의 경계를 준수합니다. 공식 심벌·라벨 뒤에 배경 마스크를 두며 인벤토리 노드를 추가하지 않습니다. DRG·Peering·VPN·FastConnect 외부 연결에는 장애물을 피하는 직각 꺾임을 허용합니다. 내부 LB 흐름의 꺾임과 우회가 늘어나는 여백 수정은 거부합니다.

VPN–CPE의 `cpe_id` 연결은 편집 가능한 `Site-to-Site VPN` 라벨을 한 번 표시합니다. VPN 프레임은 #F7F6F3 배경, Slate 100 점선과 공식 211번 자물쇠 SVG를 쓰는 프로젝트 표시 방식입니다. 제목 왼쪽에 50px를 확보하고 흰색 터널 카드를 한 열로 배열합니다. v4는 중심 X 차이가 8px를 넘는 새 배치를 거부하며, v1~v3 저장 배치는 이전 좌표로 재생할 수 있습니다.

## 명시적 복수 리전

`inventory_scope.merge`는 선택 리전×컴파트먼트의 단일 수집 결과를 합치며, 단일 리전의 `scope.region`은 유지한다. 복수 리전은 `scope.regions`/리소스 `region`을 저장하고 OCID의 리전 충돌·지역 metadata 누락·누락된 리전 스냅샷을 거부한다. 서로 다른 리전이 동일한 전역 Edge WAF 정책을 반환하면 `observed_regions`로 양쪽 관측을 보존하고 특정 리전 프레임에 귀속시키지 않는다. 관계는 모두 합친 뒤 한 번 해석한다.
공통 scaffold/AI scene은 실제 리전별 최상위 프레임과 `(region, compartment_id)` 표시 프레임을 사용한다. 같은 글로벌 컴파트먼트를 여러 번 표시할 뿐 인벤토리 ID를 복제하지 않는다. 기존 공식 아이콘·절대 좌표·부모 검증·저장 배치 서명·footer/품질은 동일 경로를 사용한다.
알려진 실제 RPC는 리전 간 원본 `peer_id`로 연결한다. 선택 리전에 있는 미조회 피어는 API 상대 리전 근거로 그 프레임에 고정한 참조이고, 범위 밖은 기존 외부 프레임이다. 여러 리전에서 공유한 근거 부족 대상은 한 리전에 임의 귀속시키지 않는다. 명시 서비스 패널도 관측 리전별로 분리하고 그룹 자체를 추론하지 않는다.
