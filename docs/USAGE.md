<a name="install-and-run"></a>
# 설치 및 실행

**한국어** · [English](en/USAGE.md)

처음 설치하거나 Codex·Hermes에 프로젝트를 연결할 때는 [첫 실행 안내](ONBOARDING.md)를 따르세요. `oci-lenz doctor --json`으로 OCI나 모델을 호출하지 않고 준비 상태를 확인할 수 있습니다. PNG가 필요하면 Draw.io Desktop을 설치하세요. 실제 조회는 로컬 OCI API 서명 프로필을 사용하며, AI 로그인과 별개입니다.

기본 구성도는 저장소의 Draw.io 스킬과 가상 참고 이미지를 사용합니다. `--references /local/sanitized-reference-images`는 사용자 지정 PNG/JPEG를 모델에 보냅니다. 모델은 절대 좌표의 컨테이너·리소스 사각형과 선택적인 경로점을 제안합니다. 생성기는 실제 이름·아이콘을 로컬에서 적용하고 XML을 검증합니다. 유효하지 않은 배치는 최대 두 번 수정 요청을 받습니다. `--no-ai`로 진단용 배치를 명시적으로 선택할 수 있습니다.

```sh
git clone https://github.com/haksuperman/OCI-Lenz.git
cd OCI-Lenz
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
oci-lenz sample --output /tmp/oci-lenz-sample
oci-lenz draw --snapshot /tmp/oci-lenz-sample/snapshot.json --output /tmp/oci-lenz-diagram
```

<a name="ai-authentication-on-each-installation"></a>
## 설치별 AI 인증

기본 `--ai-provider codex`는 각 사용자의 로컬 Codex CLI 로그인을 사용합니다. `--model`을 생략하면 로컬 설정을 따릅니다. OpenAI API 제공자에는 이미지 입력과 구조화 출력을 지원하는 모델과 `OPENAI_API_KEY`가 필요합니다. 키는 비밀 관리 도구를 통해 실행 환경에 전달하세요. `OCI_LENZ_AI_PROVIDER`와 `OCI_LENZ_AI_MODEL`에 비밀이 아닌 기본값을 지정할 수 있습니다. OpenAI 요청에는 `store=false`를 사용합니다.

모델에는 별칭, 관계 유형, 공개·비공개 Subnet 구분, 라벨의 크기와 선택된 참고 이미지를 전달합니다. 실제 이름·OCID·주소와 인증 설정은 로컬에서만 사용합니다. 구성도는 관측된 대표 IP와 이름을 보여 주고, 편집 가능한 정보 부록에는 전체 주소, 리스너와 백엔드 포트를 담습니다. 우선 주소는 관측된 주 VNIC를 기준으로 선택합니다. 이전 기록에는 관측값을 대표 주소로만 표시합니다. CIDR과 API 근거는 유지합니다.

스냅샷의 `scope.tenancy_name`과 `scope.compartment_names`를 제목에 사용합니다. 이름이 없으면 `이름 미확인`을 표시합니다. `--redact`는 제목의 이름도 숨깁니다. Draw.io와 본문 PNG에는 `<테넌시명>_architecture_<YYYYMMDD>` 형식을 적용하며 PC의 현지 생성일을 사용합니다. 파일명에 사용할 수 없는 문자는 `_`로 바뀝니다. 이름이 없으면 `unknown-tenancy`, 공유 모드에서는 `redacted-tenancy`입니다. 같은 날의 여러 결과는 별도 출력 폴더에서 관리하세요.

본문에는 VCN과 Subnet 경계를 표시합니다. VNIC·NSG·라우트 테이블과 기술 연결선의 XML은 보존하고, 편집 가능한 정보 부록에서 세부 정보를 확인할 수 있습니다. 버전 3 배치의 overview 서명이 인벤토리와 라벨 크기에 일치하면 재사용할 수 있습니다. 직각 경로는 카드와 제목을 피합니다. Backend Set은 편집 가능한 이름 태그입니다. 공용 분기선은 같은 Backend Set의 실제 연결에만 적용합니다. 같은 VCN의 IGW·NAT·Service Gateway는 해당 경계에 배치합니다.

- [참고](https://api.openai.com/v1/responses)

```sh
codex login
codex login status
oci-lenz draw --snapshot /local/private-output/snapshot.json \
  --output /local/private-diagram --ai-provider codex --model YOUR_CODEX_MODEL
```

```sh
oci-lenz draw --snapshot /local/private-output/snapshot.json \
  --output /local/private-diagram --ai-provider openai --model YOUR_API_MODEL
```

<a name="standard-overview"></a>
## 공통 구성도 규칙과 VCN별 생성

새 구성도에는 모든 프로필에 같은 규칙을 적용합니다. LB/NLB 오른쪽에 소속 Backend Set을 배치합니다. Set이 3개 이하면 근거가 확인된 백엔드에 화살표를 연결하고, 4개 이상이면 Set 안에 등록 IP를 표시합니다. API Gateway 오른쪽에는 Deployment와 설정된 대상을 표시합니다. OCI PAR에서 고유한 수집 Bucket을 확인하면 이름을 표시하며, 인벤토리에는 Bucket 식별용 해시만 남깁니다. File System은 컴파트먼트 안 VCN 바깥에, Mount Target은 확인된 서브넷에 표시합니다. Export는 인벤토리에 보존합니다.

리전·VCN·서브넷에 OCI 스타일을 적용합니다. RPC 피어 쌍은 점선 하나로 연결하고 인접 리전의 네트워크 배치를 좌우로 대응시킵니다. 확인된 OKE Pod 서브넷은 제목에 역할을 표시합니다. [OCI Architecture Diagram Toolkit](https://docs.oracle.com/en-us/iaas/Content/General/Reference/graphicsfordiagrams.htm)

```sh
oci-lenz draw \
  --snapshot "$HOME/oci-lenz-private/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-private/diagrams" \
  --per-vcn
```

VCN별 Draw.io와 PNG를 `<output>/<region>/<vcn>/`에 저장합니다. 기본 실행에서는 각 폴더에 VCN 범위의 `snapshot.json`도 저장합니다. 저장한 VCN 배치를 재생하려면 별도 `draw` 명령에 그 스냅샷과 `--reuse-layout`을 지정하세요. 호환되는 이전 배치를 다시 사용하면 해당 배치의 표현을 유지합니다. 공통 규칙을 적용하려면 `--reuse-layout` 없이 새로 생성하세요.

<a name="service-presentation-and-visual-review"></a>
## 서비스 그룹과 시각 검토

여러 VCN에 걸치는 서비스는 저장소 밖의 그룹 JSON을 `--groups`에 전달하세요. VCN 중복과 미확인 ID는 거부합니다. 저장된 배치를 재생할 때도 같은 그룹 파일을 사용합니다. 기본 배치는 API 컴파트먼트와 관측 관계를 사용합니다. 이름과 IP는 해당 리소스 도형의 편집 가능한 라벨입니다.

새 AI 배치에서 PNG를 만들면 마스킹한 이미지로 기본 시각 검토를 수행합니다. 이름·주소·그룹 제목을 가리고 라벨 크기를 유지합니다. 미리보기에는 텍스트 메타데이터와 임베디드 XML을 허용하지 않습니다. `--review-rounds`는 0–2이며 기본 1입니다. 수정안은 근거·잘림·겹침 검증을 통과해야 합니다. 남은 문제는 `needs_review`로 기록합니다. `--review-rounds 0`, `--no-ai`, `--no-png`와 배치 재사용은 추가 모델 검토를 생략합니다.

`collect`는 명시한 리전과 컴파트먼트 조합만 조회합니다. `--region`과 `--compartment-id`를 반복 지정할 수 있습니다. 별도 SDK 설정은 `--config-file`로 선택합니다. 관계는 선택 범위 병합 후 해석합니다. VNIC가 없는 인스턴스도 보존하며 범위 밖 참조는 미확인으로 둡니다. 실제 파일은 Git 밖에 보관하세요. `--redact`는 공유 PNG에서 이름·주소·그룹 제목과 기본 경로를 제외한 경로 목적지를 가립니다. Draw.io XML에는 내부 식별자가 남습니다.

`draw`는 Draw.io와 본문 PNG, `information-index.png`, `coverage.json`, `validation.json`, `visual-review.json`을 생성합니다. AI 배치 파일은 `skill-layout.json`이고, `validation.json`의 `architecture_file`에서 Draw.io 이름을 확인할 수 있습니다.

```json
{"groups":[
  {"label":"Service A","vcn_ids":["VCN_OCID_1","VCN_OCID_2"]},
  {"label":"Shared services","role":"shared","vcn_ids":["VCN_OCID_3"]}
]}
```

```sh
oci-lenz draw --snapshot /tmp/oci-lenz-sample/snapshot.json --output /tmp/oci-lenz-repeat \
  --reuse-layout /tmp/oci-lenz-diagram/skill-layout.json
oci-lenz collect --profile READONLY --region REGION \
  --compartment-id COMPARTMENT_OCID --output /local/private-output
oci-lenz draw --snapshot /local/private-output/snapshot.json \
  --references /local/reference-images --output /local/private-diagram
```

<a name="drawio-on-servers"></a>
## 서버에서 Draw.io 실행

실행 경로가 표준 위치에 없으면 `DRAWIO_BIN`으로 지정하세요. Linux에서는 Draw.io Desktop과 Xvfb를 설치하세요. `DISPLAY`가 없고 `xvfb-run`을 사용할 수 있으면 대체 화면을 사용합니다. Electron 샌드박스는 유지하세요. 서버 PNG 실행은 별도 검증이 필요합니다.

<a name="diagnose"></a>
## 진단

`draw`는 AI 배치 시작과 PNG 내보내기 시작을 표시합니다. AI 요청 제한은 기본 600초이고 `--skill-timeout 900`으로 15분을 줄 수 있습니다. 내보내기는 페이지별 최대 120초입니다. 실패 시 원문 SDK 오류나 하위 프로세스 출력 대신 서비스·API·상태를 확인하세요. 배치가 저장되면 `--reuse-layout`으로 재호출 없이 내보내기를 재시도할 수 있습니다. `--no-png`는 XML만 확인하는 데 사용합니다. `python3 -m unittest discover -s tests -v`, `codex login status`, `"$DRAWIO_BIN" --help`로 각 단계를 확인할 수 있습니다. 부분 수집에서는 `coverage.json`을 먼저 확인하세요.

<a name="synthetic-architecture-overview"></a>
## 가상 아키텍처 개요

`overview` 예제는 두 컴파트먼트와 세 VCN으로 가상 구성을 생성합니다. API 소속으로 VCN을 그룹화하며, 근거가 없으면 미지정 컴파트먼트로 둡니다. 중첩 프레임은 실제 콘텐츠에 맞춰 배치합니다. 저장 배치는 같은 XML을 재현하며 PNG는 Desktop과 글꼴에 따라 달라질 수 있습니다. `--references`로 모델에 보내는 이미지는 민감한 정보를 제거하세요.

```sh
python3 -m oci_lenz sample --scenario overview --output /tmp/oci-lenz-overview
python3 -m oci_lenz draw --snapshot /tmp/oci-lenz-overview/snapshot.json --output /tmp/oci-lenz-overview
python3 -m oci_lenz draw --snapshot /tmp/oci-lenz-overview/snapshot.json \
  --reuse-layout /tmp/oci-lenz-overview/skill-layout.json --output /tmp/oci-lenz-replay
```

<a name="explicit-presentation-groups"></a>
## 명시적 서비스 그룹

`service-map`은 가상 예제 이름이며, 구성도 엔진은 공통 아키텍처 생성기를 사용합니다. 스냅샷의 `presentation.groups` 또는 `--groups`로 이름이 있는 패널을 지정할 수 있습니다. 모델은 소속을 추론하지 않습니다. 남은 VCN은 API 컴파트먼트에 표시합니다. XML은 기술 리소스와 관계를 유지하고, 본문은 관측된 백엔드 흐름에 집중합니다. Backend Set 소속 표시의 화살표 방향이 달라도 `BackendSet.lb_id` 근거는 보존합니다.

```sh
oci-lenz sample --scenario service-map --output /tmp/oci-lenz-explicit-groups
oci-lenz draw --snapshot /tmp/oci-lenz-explicit-groups/snapshot.json \
  --output /tmp/oci-lenz-group-diagram
```

```json
{"presentation":{"groups":[
  {"label":"Example service","vcn_ids":["synthetic-vcn"]},
  {"label":"Shared services","role":"shared","vcn_ids":["synthetic-shared-vcn"]}
]}}
```

<a name="synthetic-topology-regression-matrix"></a>
## 가상 토폴로지 회귀 검증

기본 실행은 모델을 호출하지 않는 진단입니다. `--ai`를 사용하면 로컬 모델과 시각 검토를 포함합니다. `matrix-report.json`에는 리소스 수, 해시, XML 재현, PNG 크기와 품질을 기록합니다. PNG는 청크·CRC·픽셀·금지 메타데이터를 검사합니다. 실패 이후에도 나머지 사례를 진행하며 실패나 검토 필요가 있으면 0이 아닌 상태로 끝납니다. `--resume`은 스냅샷과 모드가 일치하고 기존 산출물과 해시가 유효한 사례를 재사용합니다. 진단 통과와 AI 시각 검토 통과는 별도로 해석하세요.

- [`artifacts/ai-quality`](../artifacts/ai-quality/README.md)

```sh
python scripts/validate_scenarios.py --output /tmp/oci-lenz-topology-matrix
python scripts/validate_scenarios.py --case long-names --ai --output /tmp/oci-lenz-topology-ai
# Actual AI designs at several scales; consumes the current user's model quota.
python scripts/validate_scenarios.py --ai --case basic --case overview --case fanout --case dense --output /tmp/oci-lenz-quality
# Revalidate unchanged passing cases without another model call.
python scripts/validate_scenarios.py --ai --resume --case basic --case overview --case fanout --case dense --output /tmp/oci-lenz-quality
```

<a name="drg-and-peering-scope"></a>
## DRG와 Peering 조회 범위

선택 범위의 DRG, DRG Attachment, LPG와 RPC를 수집합니다. `ListDrgAttachments`에는 모든 Attachment 유형을 요청하고 `network_details.id/type`을 우선 사용합니다. `peer_id` 관계는 API 근거로 보존합니다. `PEERED`지만 피어 ID가 없으면 미확인으로 표시합니다. 모든 외부 조회는 선택 범위에 따릅니다. 알려진 네트워크 유형은 VCN, RPC, IPSec 터널, Virtual Circuit이며 그 외 참조는 지원 범위를 구분해 기록합니다. DRG 경로 정책과 실제 트래픽 도달성은 검증 범위 밖입니다. Attachment를 노출하지 않고 관측된 DRG와 대상 연결을 그리되 정확한 API 근거를 XML에 보존합니다.

- [Oracle SDK](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/core/client/oci.core.VirtualNetworkClient.html)
- [Core IAM reference](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/corepolicyreference.htm)

```sh
oci-lenz sample --scenario network-peering --output /tmp/oci-lenz-network-sample
oci-lenz draw --snapshot /tmp/oci-lenz-network-sample/snapshot.json --output /tmp/oci-lenz-network-diagram
# Explicit diagnostic run without model calls:
oci-lenz draw --snapshot /tmp/oci-lenz-network-sample/snapshot.json --output /tmp/oci-lenz-network-diagnostic --no-ai
```

## Oracle Base Database Service

지정 범위의 `ListDbSystems`와 시스템별 `ListDbNodes`로 Base DB 인프라를 수집합니다. VM·BM Base DB를 지원하며 사용자 DB·PDB 카탈로그와 Data Guard는 범위 밖입니다. Exadata는 별도 유형으로 처리합니다. 본문에는 시스템 아이콘과 실제 이름, 관측된 클라이언트 Node IP를 표시합니다. 백업 네트워크와 Node의 VNIC 관계는 스냅샷·정보 부록에 보관합니다. 관측하지 못한 주소는 비워 둡니다. Backend Set이 Node를 참조하는 경우 화면상 연결점을 시스템에 둘 수 있으며 XML에는 원래 대상과 근거가 남습니다.

- [Oracle Base DB shapes](https://docs.oracle.com/en/cloud/paas/base-database/guide/dbs-about.html)
- [IAM requirements](https://docs.oracle.com/en/cloud/paas/base-database/guide/policy-details.html)

```sh
oci-lenz sample --scenario base-database --output /tmp/oci-lenz-base-db
oci-lenz draw --snapshot /tmp/oci-lenz-base-db/snapshot.json --output /tmp/oci-lenz-base-db-diagram
```

### IPSec VPN

기존 `collect` 명령으로 지정 컴파트먼트의 CPE, IPSec 연결, 각 연결의 터널을
함께 수집합니다. 구성도는 VPN 연결과 확인된 CPE를 표시합니다. 관측한 터널 상태·라우팅 방식·정적 경로는 인벤토리에 남습니다. 범위 밖 CPE와 DRG는 대상 미확인으로 표시합니다.

가상 데이터 재현:
```sh
oci-lenz sample --scenario ipsec-vpn --output "$HOME/oci-lenz-validation/ipsec-vpn"
oci-lenz draw --snapshot "$HOME/oci-lenz-validation/ipsec-vpn/snapshot.json" --output "$HOME/oci-lenz-validation/ipsec-vpn/diagrams"
```

### DRG 직접 연결과 배치

Attachment 상자·이름·경계는 본문과 정보 페이지에서
표시하지 않습니다. 기존 스냅샷을 그대로 사용할 수 있으며, 수집기와 원본 API
관계는 유지합니다. 하나의 Attachment에서 확인된 DRG와 네트워크 끝점을 직접
연결하고, 연결선 메타데이터에 그 Attachment ID와 API 필드를 보존합니다.
RPC 소속 선 등과 중복되면 한 선으로 표현하되 모든 근거를 유지합니다.

첫 리전은 VCN을 DRG 왼쪽, VPN을 오른쪽에 배치합니다. 인접 리전은 양쪽을 바꿉니다. Remote Peering은 DRG 위에 배치합니다.
대상이 범위 밖이거나 확인되지 않으면 `대상 미확인`으로 유지합니다.
실제 OCI Attachment를 삭제하거나 IAM 정책을 변경하는 작업은 하지 않습니다.
기존 Attachment 표시용 저장 배치는 `--reuse-layout` 없이 다시 생성하세요.

`validation.json.routing_quality.network_edge_crossings`는 네트워크와 관련된
선 사이의 교차·접촉 수, `network_overlap_length`는 겹친 길이(페이지 좌표)
입니다. 실제 공통 끝점 접속 구간과 역방향 같은 끝점 쌍은 제외합니다.
배선 품질은 `validation.json`에서 확인합니다. AI 후보가 모두 배치 검증을 통과하지 못하면 CLI가 이 상태를 알리고 공통 로컬 배치로 생성합니다.

가상 예제:
```sh
oci-lenz sample --scenario drg-centered --output "$HOME/oci-lenz-validation/direct-drg"
oci-lenz draw --snapshot "$HOME/oci-lenz-validation/direct-drg/snapshot.json" --output "$HOME/oci-lenz-validation/direct-drg/diagrams"
```

<a name="ipsec-vpn-내부-터널-표시"></a>
### IPSec VPN 연결 표시

IPSec 연결마다 편집 가능한 VPN 박스 하나를 표시합니다. 확인된 API 관계에 따라 DRG → VPN → CPE로 연결합니다. 터널의 관측 정보는 인벤토리에 남으며, 조회 실패와 0건은 `coverage.json`에서 구분할 수 있습니다.

### FastConnect

기존 `collect` 명령으로 같은 리전·컴파트먼트의 Virtual Circuit, Cross-Connect
Group, Cross-Connect를 함께 수집합니다. DRG의 아래쪽에 FastConnect 분기를
배치하고 Oracle 공식 FastConnect SVG 심볼을 사용합니다. VC의 gateway_id와
물리 매핑 ID만 연결 근거로 쓰며, Cross-Connect 포트는 실제 소속 그룹 안에
표시합니다. CPE나 공급자 장비를 IP·이름으로 추정해서 연결하지 않습니다.

Public 회선에 DRG 참조가 없으면 독립 리소스로 유지합니다. 공급자 관리 회선의
물리 참조가 범위 밖이면 대상 미확인으로 표시하며, 매핑 자체가 없으면 물리
장비를 임의로 추가하지 않습니다. BGP 상태·VLAN·속도는 정보 페이지에 보존하고,
본문에는 실제 이름과 관측된 Customer/Oracle 피어링 IP를 표시합니다.
BGP UP이나 ACTIVE는 실제 애플리케이션 통신 검증 결과가 아닙니다.
BGP MD5 키, MACsec·장비 설정, LOA와 공급자 키는 저장하지 않습니다.
VPN-over-FastConnect의 터널 연계나 BGP 경로 분석은 이번 범위에 포함하지 않습니다.

가상 예제:
```sh
oci-lenz sample --scenario fastconnect --output "$HOME/oci-lenz-validation/fastconnect"
oci-lenz draw --snapshot "$HOME/oci-lenz-validation/fastconnect/snapshot.json" --output "$HOME/oci-lenz-validation/fastconnect/diagrams"
```

## 배치 품질과 반복 신규 생성 검증

기본 실행은 기존과 동일하다. `validation.json`의 `layout_quality`에서 코드가
측정한 교차·겹침·리소스/제목 침범·간격 부족·연결선 우회·여백을 확인할 수 있다.
`loss`는 같은 스냅샷/라벨의 후보끼리 비교하며 낮을수록 좋다. 다른 고객사나 다른
리소스 개수의 결과를 이 값으로 비교하지 않는다.

AI 수정본은 기존보다 점수가 낮아지고 모호한 교차·겹침·침범·비직각 구간이 늘지 않을 때만
채택한다. 최초 캔버스 대비 면적 25% 초과 증가도 거절한다. `visual-review.json`에
최초/최종 평가와 `decisions`의 채택·거절 이유가 남는다. 기본 수정 예산은 1회이며
`--review-rounds 0/1/2`로 지정한다. 자동 AI 호출 횟수는 추가하지 않았다.

AI가 수용하더라도 코드가 측정한 문제가 남으면 `needs_review`다. 실패를 숨기거나
리소스/연결선을 삭제해서 점수를 맞추지 않으며 편집 가능한 산출물은 보존한다.
`--reuse-layout`, `--no-ai`, `--no-png`에서도 코드 평가는 수행하되 추가 AI 검토는
호출하지 않는다. 코드는 글꼴별 실제 픽셀 렌더링이나 미적 완성도를 보장하지 않는다.

같은 가상 스냅샷으로 배치 재사용 없이 3번 신규 생성하려면:

```sh
python scripts/validate_repeatability.py --case fastconnect --repeats 3 \
  --output /tmp/oci-lenz-repeatability
```

복잡한 사례는 `--case dense` 또는 `--case fanout`으로 검증한다. 각 실행의
Draw.io·PNG·검증 JSON과 상위 `repeatability-report.json`을 확인한다. 실패와
검토 필요 결과도 포함하며, 문제가 남으면 명령은 0이 아닌 종료 코드를 반환한다.
`--no-ai`는 구조 진단용으로 AI 균등성 검증 결과로 해석하지 않는다. 실행별로
AI 사용량이 발생하므로 기본 반복은 3회, 허용 범위는 2~10회다.

디자인 평가 v2는 `layout_quality.metrics`에 컨테이너별 최악/평균 불필요 여백,
큰 내부 간격, 카드 크기 과장, 정렬 및 실제 LB/backend 관계의 흐름 정렬을 추가한다.
`design_feedback`의 리소스 ID는 AI용 별칭이며, `suggested_width/height`는 수집된
리소스 개수와 라벨에서 계산한 참고 크기다. 코드가 이 값으로 도형을 자동 재배치하지
않는다. 실제 이름·IP와 모든 API 관계는 유지한다.

최초 생성과 검토에 같은 간격 기준을 전달하며, 리소스가 적은 Subnet을 큰 형제
Subnet 크기에 맞춰 늘리지 않도록 한다. 필요한 DRG 연결 공간과 긴 제목 공간은
보존한다. v1/v2 점수는 직접 비교하지 말고 같은 버전으로 다시 평가해야 한다.

공통 연결 규칙은 새 생성 때마다 적용한다. `skill-layout.json`의 장면별
`connector_rule_version: 1`은 실제 아이콘 접속 축 검증을 거쳤음을 나타낸다.
화살촉 진입 방향뿐 아니라, 단일 내부 리소스가 있는 API 컨테이너와 외부 리소스의
접속 높이도 맞춘다. 장애물 없이 같은 축에 놓인 선은 불필요한 꺾임 없이 그린다.

예전 저장 배치가 이 기준을 어기면 `connector_alignment_errors`로 표시한다.
새 규칙으로 다시 배치하려면 `--reuse-layout` 없이 생성한다. 코드가 기존 리소스
좌표를 임의로 이동시키거나 특정 고객사·리소스 이름별 예외를 넣지는 않는다.
분기나 제목·다른 리소스를 피해야 하는 구간의 필요한 직각 꺾임은 유지한다.

## 확장 DB 서비스

기존 `collect` 명령에 MySQL → Autonomous DB → ExaCC → ExaCI → Exascale 수집을
추가했다. SDK 최소 버전은 `oci>=2.191,<3`이며 기존 설치는 `python -m pip install -e .`
명령으로 의존성도 갱신한다. 서비스별 권한이 없으면 해당 API 실패를 coverage에
기록하고 다른 수집을 계속한다. 성공 0건과 실패는 구분한다. Search 비교는 기존
리소스만 대상으로 하며 새 DB 서비스의 완전성을 보장하지 않는다.

| 서비스 | 수집·표시 범위 |
| --- | --- |
| MySQL | DB System 목록과 개별 GetDbSystem의 Subnet·NSG·IP·포트·버전·HA 및 HeatWave 연결 여부. 개별 조회 실패 시 목록의 System/IP 유지 |
| Autonomous DB | Serverless/public/private 및 Dedicated DB, Container DB, Autonomous VM Cluster와 Cloud Autonomous VM Cluster, 레거시 Autonomous Exadata Infrastructure. 실제 private_endpoint_ip와 소속 ID만 사용 |
| ExaCC | Exadata Infrastructure, VM Cluster, VM Cluster Network의 client/backup 주소와 SCAN, 요청 범위로 확인한 DB Node. 온프레미스 네트워크를 OCI Subnet/VCN으로 추정하지 않음 |
| ExaCI | Cloud Exadata Infrastructure, Cloud VM Cluster, DB Node/VNIC, client/backup Subnet·NSG 및 GetPrivateIp로 확인한 SCAN IP. 레거시 Exadata.* DbSystem은 Base DB와 별도 종류로 유지 |
| Exascale | Exadb VM Cluster, Exascale DB Storage Vault, DB Node/VNIC 및 client/backup 네트워크. 기존 CloudVmCluster/VmCluster의 Vault 참조도 보존 |

기본 구성도는 실제 Display Name과 관측 IP를 표시한다. DB Node는 소속 System/VM
Cluster로 모아 client IP를 표시하고 개별 Node/VNIC는 XML·정보 페이지와 선택한
정보 페이지에 보존한다. Backup 주소·포트·버전·상태는 정보 페이지에 둔다.
클러스터의 SCAN 조회가 실패하면 주소를 만들지 않는다. 공개 Autonomous DB의
DNS/접속 문자열로 IP나 Subnet을 만들지 않는다. Dedicated DB가 Subnet을 제공하지
않으면 부모 클러스터의 Subnet을 DB 자체의 소속으로 복사하지 않는다.

MySQL/Autonomous/클러스터의 실제 private endpoint가 LB VCN 안에서 유일하게
확인되면 설정된 Backend IP를 연결한다. 주소가 중복되거나 VCN 소속이 미확인이면
`대상 미확인`으로 남긴다. Node로 향하는 Backend의 화면상 끝점만 소속 Cluster로
모으며 `ociEvidenceTarget`에는 원래 Node를 유지·검증한다. 도달성을 뜻하지 않는다.

MySQL·Autonomous·Exadata·ExaCC는 번들 Oracle 공식 아이콘을 사용한다. 번들에
전용 Exascale/Vault 심볼이 없어 Exadb VM Cluster에는 Exadata 아이콘을 사용하고
Storage Vault와 온프레미스 VM Cluster Network는 편집 가능한 논리 태그로 표시한다.
인프라와 클러스터는 소속 ID로 연결하며 이를 임의의 VCN 컨테이너로 만들지 않는다.

DB 암호·wallet·접속 문자열·태그·SSH 키·고객 연락처·장비 설정은 보존하지 않는다.
SQL 접속, DB Home/일반 Database/PDB 카탈로그, Data Guard, MySQL 복제/Channel과
개별 HeatWave 노드, Exadata 물리 DB Server 및 저장 서버 인벤토리는 이번 범위가 아니다.
명시한 컴파트먼트 밖의 부모는 추가 조회하지 않으며, 선택된 다른 컴파트먼트에서
수집된 부모는 병합 후 연결한다. ExaCC Network List에는 부모 Infrastructure ID와
현재 선택 컴파트먼트 필터를 함께 적용한다.

각 서비스의 독립 합성 예제는 `mysql`, `autonomous-db`, `exacc`, `exaci`, `exascale`이다.

```sh
oci-lenz sample --scenario mysql --output /tmp/oci-lenz-mysql
oci-lenz draw --snapshot /tmp/oci-lenz-mysql/snapshot.json --output /tmp/oci-lenz-mysql/diagrams
python scripts/validate_scenarios.py --case mysql --case autonomous-db --case exacc --case exaci --case exascale --output /tmp/oci-lenz-db-validation
```

행렬 명령의 기본 실행은 모델 없는 구조 진단이며 실제 AI 품질 합격이 아니다.
Draw.io Desktop을 실행할 수 없는 환경에서는 `draw --no-ai --no-png`로 XML만
검증한다. 이 결과는 PNG 시각 검수나 실제 OCI API 검증을 대신하지 않는다.


Dedicated ADB의 Container DB·VM Cluster·Infrastructure는 API에서 수집된 참조가
있을 때만 관계선으로 표시한다. Serverless ADB에 이를 임의로 추가하지 않는다.
DB 관계선은 공통 교차 회피와 접속 면 선택을 사용한다. 기존 저장 배치를
`--reuse-layout`으로 다시 그려도 도형 위치·크기·Subnet 소속은 유지하고 연결선을
현재 규칙으로 재생성한다. 복잡한 배치에서 모든 교차 제거를 보장하지 않으며
남은 문제는 `validation.json`의 품질 경고로 확인한다.

## Network Load Balancer (NLB)

`collect`는 기존 LB와 별도로 Network Load Balancer, Listener, Backend Set 및
Backend를 읽기 전용으로 수집한다. NLB의 실제 단일 Subnet과 NSG 연결을 보존하고,
기본 구성도에는 이름·관측 IP를 표시한다. Backend Set은 기존 네모 태그로 표시한다.
Listener·포트·대상 상세는 정보 페이지에 보존한다. 번들에 전용 NLB 심볼이 없어
Oracle 공식 일반 Load Balancer 심볼을 사용한다.

백엔드에 Instance/Private IP OCID가 지정되면 수집된 리소스와 정확히 대조한다.
대상이 조회 범위 밖이거나 ID가 중복/미확인이면 `대상 미확인`으로 남기며, 같은
IP가 보인다는 이유로 다른 리소스에 연결하지 않는다. IP만 지정된 경우에는
NLB와 같은 VCN에서 유일한 관측 VNIC/DB endpoint가 있을 때 연결한다. Private IP
OCID는 새 수집부터 저장되므로 기존 스냅샷은 재수집이 필요하다. 구성 관계를
보여주는 것이며 소스 IP 보존·보안 규칙·헬스 상태·실제 트래픽 도달성을 검증하지 않는다.

```sh
oci-lenz sample --scenario network-load-balancer --output /tmp/oci-lenz-nlb
oci-lenz draw --snapshot /tmp/oci-lenz-nlb/snapshot.json --output /tmp/oci-lenz-nlb/diagrams
python scripts/validate_scenarios.py --ai --case network-load-balancer --output /tmp/oci-lenz-nlb-validation
```

## Regional Web Application Firewall (WAF)

`collect`는 선택 컴파트먼트의 Regional WAF 연결을 수집한다. 구성도에서는 WAF를
VCN·Subnet 밖에 두고, API의 `load_balancer_id`가 가리키는 LB를 향해 화살표를
그린다. WAF에는 실제 이름과 Oracle 공식 WAF 아이콘을 표시하며 IP를 만들지 않는다.
LB가 조회 범위 밖이면 `대상 미확인`으로 남기고 추가 조회하지 않는다. 여러
컴파트먼트를 명시해서 함께 수집하면 병합된 실제 LB OCID로 연결한다.
화살표는 WAF 보호 설정 관계이며 별도 프록시 홉이나 트래픽 검증 결과가 아니다.

정책 ID는 최소 메타데이터로 보존한다. 규칙·로그·인증정보·정책 본문은 조회/저장하지
않는다. Edge WAF(WAAS)는 아래의 별도 수집 경로를 사용한다. Regional WAF에는
도메인·IP·이름을 이용한 LB 추정 연결을 적용하지 않는다.

```sh
oci-lenz sample --scenario regional-waf --output /tmp/oci-lenz-waf
oci-lenz draw --snapshot /tmp/oci-lenz-waf/snapshot.json --output /tmp/oci-lenz-waf/diagrams
python scripts/validate_scenarios.py --ai --case regional-waf --output /tmp/oci-lenz-waf-validation
```

## Edge WAF (WAAS)

`collect`는 지정한 리전 API와 컴파트먼트에서 Edge 정책 목록과 해당 정책의 상세를
조회한다. Edge WAF는 전역 서비스이며, 그림의 리전 프레임은 조회 범위를 나타낼 뿐
물리 배치 리전을 뜻하지 않는다. Edge WAF에는 VCN·Subnet 소속을 만들지 않는다.
Regional WAF와 구분한 리소스로 실제 정책 이름과 Oracle 공식 WAF 아이콘을 표시한다.

목록에서 `DELETED`로 확인되면 상세 조회를 생략한다. 상세 조회가 `DELETED`를
반환한 경우도 스냅샷에서 제외한다. `coverage.json`의 `list_waas_policies` 성공
기록은 원래 API 반환 건수 `count`와 해당 조회 범위의 제외 건수
`excluded_deleted_count`를 함께 제공한다. `DELETING`을 포함한 기타 상태의
처리는 기존과 같다. 저장된 스냅샷으로 새 구성도를 생성할 때도 삭제 완료 정책과
Origin 연결을 생략한다. 삭제된 정책이 포함된 이전 배치 파일은 새로 생성해야 한다.

기본 `waf_config.origin`과 선택된 `origin_groups`의 Origin만 연결한다. 사용되지 않은
Origin은 그리지 않는다. Origin의 IP가 수집된 공개 LB/NLB 또는 Compute IP와 유일하게
일치하면 해당 리소스로 연결한다. Regional WAF의 직접 LB OCID 연결과 달리, 이는
설정된 Origin과 관측 주소의 대조 결과다. DNS 조회·포트/헬스/도달성 검증은 하지 않는다.
호스트명·비공개 IP·중복·범위 밖 대상은 `대상 미확인` 논리 Origin 태그에 설정된
호스트만 표시한다. 도메인/CNAME이나 리소스 이름으로 대상 LB를 추정하지 않는다.

상세 조회가 실패해도 정책은 보존하고 coverage와 Origin 상태에 미확인으로 기록한다.
성공했지만 선택된 Origin이 없는 경우는 `not_configured`로 구분한다. URI의 사용자명·
암호·경로·쿼리·fragment와 커스텀 헤더·인증서·규칙 본문은 저장하지 않는다.
기존 `waas: unsupported` 스냅샷은 재수집해야 새 리소스가 추가된다.

```sh
oci-lenz sample --scenario edge-waf --output /tmp/oci-lenz-edge-waf
oci-lenz draw --snapshot /tmp/oci-lenz-edge-waf/snapshot.json --output /tmp/oci-lenz-edge-waf/diagrams
python scripts/validate_scenarios.py --ai --case edge-waf --output /tmp/oci-lenz-edge-waf-validation
```

### 연결선 규칙과 기존 배치

새 생성에는 미확인 대상 근접 배치·병렬 분기 정렬 힌트와 전체 연결선의
교차 회피가 공통 적용된다. 기존 저장 배치를 재사용하면 리소스 위치는
유지하고 연결 경로만 다시 계산한다. 미확인 대상이 멀리 배치된 기존 결과의
리소스 위치까지 개선하려면 새 AI 배치를 생성한다. 품질 결과의
`remote_unknown_targets`, `fanout_misalignment`는 경계 제약을 고려해 검토할
항목이며, 직각 연결이나 AI 검수 통과가 트래픽 도달성을 뜻하지 않는다.

### 백엔드셋 하단 상태 표시

확인된 백엔드에 연결할 수 없는 등록은 같은 Backend Set의 라벨에 IP 또는 미확인 상태로 표시합니다. 성공한 빈 목록은 `등록 없음`, 조회 실패는 `백엔드 조회 불가`, 관측 상태가 없는 기존 스냅샷은 `백엔드 조회 상태 미확인`으로 표시합니다. 저장한 인벤토리로 새 배치를 생성할 수 있습니다.

### 짧은 경로와 점프 아치

연결선은 열린 화살표와 일정한 굵기를 사용하며, 독립적인 선의 명확한 수직
교차는 점프 아치로 구분한다. 아치는 연결 지점이 아니다. 같은 부모의 실제
분기만 공통선을 사용한다. 리소스·글자 관통과 서로 다른 선의 겹침은 계속
검토 대상이며, 끝점이나 꺾임 근처·밀집 교차는 아치 스타일만으로 통과하지 않는다.

품질 v4에서 `edge_crossings`는 원래 교차 수, `bridged_crossings`는 아치를
표시할 공간이 있는 교차 수, `unbridged_crossings`는 남은 모호한 교차 수다.
안전하게 표시된 교차 수가 늘더라도 경로와 꺾임이 줄어 품질이 개선될 수 있다.
기존 배치의 좌표는 그대로 두고 재렌더링해 새 연결선 규칙을 적용할 수 있다.
이전 품질 버전과 새 점수의 숫자를 직접 비교하지 말고 길이·꺾임·침범 및
모호한 교차 지표와 PNG를 함께 확인한다.

### OCI Cache · PostgreSQL · OpenSearch

기존 collect에 세 서비스가 자동 포함된다. 리전·컴파트먼트·프로필 입력과
다이어그램 생성 명령은 동일하며, 서비스별 List/Get 실패는 coverage에 남는다.
정상 목록 0건과 권한 부족/호출 실패를 구분한다. 상세 읽기에 실패하면 목록의
이름과 ID는 유지하지만 Subnet이 확인되지 않은 리소스를 임의 배치하지 않는다.
`network_status=unavailable|not_reported`는 정보 페이지에서 확인할 수 있다.

| 서비스 | API/관계 | 기본 표시 |
| --- | --- | --- |
| OCI Cache | ListRedisClusters/GetRedisCluster의 subnet_id, nsg_ids 및 Primary/Replica/Discovery IP | 공식 심벌·클러스터 이름·대표 IP |
| PostgreSQL | ListDbSystems/GetDbSystem의 network_details, GetConnectionDetails의 Primary/Reader/Instance IP | 공식 PostgreSQL 도형·System 이름·대표 IP |
| OpenSearch | ListOpensearchClusters/GetOpensearchCluster의 subnet_id, vcn_id, nsg_id 및 Search/Dashboard IP | 공식 OpenSearch 도형·클러스터 이름·대표 IP |

대표 IP 외 주소는 정보 페이지에 유지한다. PostgreSQL은 실제 연결 상세의
Primary를 우선하고 연결 조회 실패 시 관측된 network_details 주소를 유지한다.
FQDN을 DNS로 풀거나 개별 데이터 노드를 가상 Compute로 만들지 않는다.
서로 다른 서비스 사이 연결은 API 근거 없이 추가하지 않는다.
Cache는 Oracle 공식 발표자료에서 Cache 표현에 사용한 기존 NoSQL 심벌을 재사용한다. 전용 Cache 도형을 새로 만든 것은 아니며, Cache와 NoSQL 서비스의 kind·소속·관계는 별도로 유지한다.

가상 예제는 `sample --scenario managed-data`, `oci-cache`, `postgresql`,
`opensearch`로 생성한다. `scripts/validate_scenarios.py --case managed-data`
등으로 실제 OCI 없이 동일 생성기와 PNG 내보내기를 검증할 수 있다.
실제 환경은 권한과 해당 리소스가 준비되면 별도로 수/주소/관계를 대조한다.

### OCI Cache 공식 심벌 · NoSQL

Cache는 태그 대신 공식 library 46번 심벌을 사용한다. 기존 태그 배치와 크기가
달라지므로 Cache가 포함된 이전 skill-layout.json은 새 배치로 생성한다.
NoSQL도 같은 공식 심벌을 쓰며 테이블 이름만 표시한다. ListTables에 IP나
Subnet 정보가 없으므로 주소를 만들어 표시하거나 DNS 조회를 하지 않는다.

기존 collect에 NoSQL ListTables가 자동 포함된다. 필요한 추가 권한은
`inspect nosql-tables`이며 앱이 정책을 적용하지 않는다. 테이블 OCID·이름·
컴파트먼트·lifecycle만 저장하고 스키마·DDL·행·인덱스·사용량·리전 간 복제는
조회하지 않는다. NoSQL 테이블은 실제 소유 컴파트먼트 안, VCN/Subnet 밖에
표시한다. VCN이 없는 NoSQL 단독 컴파트먼트도 지원한다. SGW가 존재한다고
테이블에 연결선을 추가하지 않으며 애플리케이션 사용 관계도 추론하지 않는다.

가상 예제: `sample --scenario cache-nosql`, `nosql`, `nosql-only`와 --output을
사용한다. 동일 이름의 `scripts/validate_scenarios.py --case ...`로 API 호출 없이
Draw.io/PNG와 재생성을 검증한다. 운영용 collect/draw 명령은 기존과 동일하다.

## Object Storage / Container Registry / DevOps

기존 `oci-lenz collect` 명령에 자동 포함된다. Object Storage 버킷, OCIR 저장소,
DevOps 프로젝트·코드 저장소·빌드/배포 파이프라인·배포 환경을 수집한다. 실제
컴파트먼트 안·VCN 밖에 공식 아이콘과 이름으로 표시한다. 이 메타데이터에 IP는
없으므로 임의 IP나 SGW 연결을 추가하지 않는다. DevOps 선은 API가 확인한 프로젝트
소속이며 실행 순서가 아니다. 스테이지·실행 이력·배포 대상 상세는 이번 범위 밖이다.

버킷 OCID 확인에는 GetBucket 권한이 필요하다. 실패하면 ListBuckets에서 확인한
이름을 유지하고 `identity_status=list_summary`로 구분하며 coverage에 실패를 남긴다.
GetNamespace 실패 시 ListBuckets는 `skipped`로 기록한다. 실제 조회 0건과 다르다.
객체 내용·이미지·소스코드·파이프라인 변수·로그는 읽거나 저장하지 않는다.

가상 검증 시나리오는 `regional-services`, `regional-services-only`이며 기존
`python scripts/validate_scenarios.py --case regional-services --output PATH`와
동일 경로로 재현한다. AI 배치/검토를 함께 검증하려면 `--ai`를 추가한다.

## OCI GoldenGate (OCIGG)

기존 collect 명령으로 GoldenGate 배포도 수집한다. ListDeployments와 GetDeployment의
최소 메타데이터만 저장하고 공식 아이콘 아래 실제 이름과 관측된 Private/Public IP를
표시한다. 도형의 Subnet 소속은 고객 VCN Private Endpoint의 subnet_id 기준이다.
공개 프런트엔드용 load_balancer_subnet_id로 대체하거나 내부 LB를 새로 그리지 않는다.

상세 조회가 거부되어도 목록에서 확인한 이름·OCID·Subnet·IP는 유지한다.
`detail_status=unavailable`, `nsg_status=unavailable`는 NSG가 없다는 뜻이 아니다.
상세 응답에 NSG가 생략되면 not_reported, 성공한 빈 목록이면 ok로 구분한다.
Subnet이 미확인일 때 이름·IP·공개 여부로 임의 Subnet을 찾거나 DNS 조회를 하지 않는다.
DB 연결 설정·접속 계정·복제 프로세스·소스/타깃 흐름·데이터는 수집하지 않는다.

```sh
python scripts/validate_scenarios.py --ai --case goldengate --output /tmp/oci-lenz-goldengate
```
기존 스냅샷에는 자동으로 리소스가 추가되지 않으므로 실제 OCIGG 반영에는 collect를
다시 수행한다. 구성도 재배치만 하려는 경우에는 기존 snapshot을 그대로 사용할 수 있다.

## File Storage · API Gateway · OCI Functions

기존 `collect` 명령으로 세 서비스도 함께 수집한다. 리전·컴파트먼트·로컬 프로필
지정 방식은 같다. API별 추가 권한은 [IAM](IAM.md#file-storage--api-gateway--oci-functions)을
참고한다. IAM 정책은 앱에서 변경하지 않는다. 기존 snapshot에는 새 서비스가
없으므로 실제 환경 반영 시 사용자가 collect를 다시 수행해야 한다.

- File Storage: AD별 File System/Mount Target, Export와 실제 Subnet/NSG/IP.
  File System은 컴파트먼트 안 VCN 밖, Mount Target은 실제 Subnet에 둔다.
  ExportSet ID 조인으로 인벤토리의 Export 관계를 보존한다. NFS 클라이언트 마운트나
  Compute의 파일 사용 관계는 조회/추정하지 않는다. Export 경로/옵션은 제외한다.
- Functions: Application/Function 소속, Application의 모든 Subnet/NSG.
  다중 Subnet Application과 Function은 한 번 표시하며 관측 Subnet ID의 안정된
  정렬로 시각적 기준점을 고른다. Function 위치는 실제 실행 Subnet 확정이 아니다.
  함수 코드·환경·이미지·설정·호출 URL은 저장하지 않고 함수를 실행하지 않는다.
- API Gateway: Gateway의 관측 IP/Subnet/NSG, Deployment의 실제 Gateway 소속과
  설정된 Function/HTTP 백엔드. HTTP는 안전한 host/port만 저장하고 인증정보·경로·
  쿼리·헤더·정책은 제외한다. Dynamic Routing도 설정된 후보만 추출한다.
  HTTP Private IP는 Gateway의 관측 VCN에서 유일한 VNIC/Compute 또는 LB/NLB에만,
  공개 IP는 수집된 공개 엔드포인트 중 유일한 대상에만 연결한다. DNS 조회 없이
  호스트명/모호한 IP/범위 밖 대상은 `대상 미확인`으로 둔다.

목록 0건은 coverage의 `ok/count: 0`, 실패는 `failed/permission_denied`다.
AD 조회가 실패하면 File System/Mount Target 목록은 `skipped`로 기록하며
Export 목록은 독립적으로 시도한다. 상세 조회 실패 시 목록 리소스를 보존하고
`detail_status`/`backends_status`/`address_status`로 미확인을 구분한다.
연결선은 구성 관계이며 실제 통신 도달성 검증 결과가 아니다.

Oracle 공식 File Storage(10), Functions(2), API Gateway(79) 아이콘을 사용한다.
Mount Target은 File Storage 심벌을 재사용하며 전용 아이콘이라고 주장하지 않는다.
Deployment는 편집 가능한 논리 태그다. OSN 영역은 추가하지 않는다.

가상 검증(실제 OCI 조회 없음):
```sh
python scripts/validate_scenarios.py --case file-storage --case functions --case api-gateway --case application-services --output /tmp/oci-lenz-app-services
python scripts/validate_scenarios.py --ai --case application-services --output /tmp/oci-lenz-app-services-ai
```
기본 CLI 경로로 단일 문서를 생성하려면:
```sh
oci-lenz sample --scenario application-services --output /tmp/oci-lenz-app-snapshot
oci-lenz draw --snapshot /tmp/oci-lenz-app-snapshot/snapshot.json --output /tmp/oci-lenz-app-diagram
```

## LB와 NLB의 백엔드 연결

LB와 NLB 모두 Backend Set의 등록 IP를 수집된 VNIC/Private IP와 같은 규칙으로
대조한다. 동일 VCN에서 유일하게 일치하는 VM 또는 지원 엔드포인트로 화살표를
연결한다. NLB의 정확한 target_id가 이미 수집된 Instance/PrivateIp와 일치하면
그 관계를 우선 사용할 수 있다. target_id의 보완 조회 성공은 IP 매칭의 필수
조건이 아니다. 같은 IP가 여러 대상에 있거나 범위 밖이면 임의로 연결하지 않는다.

수집한 리소스와 일치하지 않는 등록 IP는 Backend Set에 함께 표시합니다.
`--redact`를 사용하면 해당 IP를 숨깁니다.

IP가 이미 있으면 불필요한 GetPrivateIp/GetVnic/GetInstance를 호출하지 않는다.
IP가 없는 OCID 등록은 범위 내 읽기 전용 보완 조회가 가능하며, 그 진단은
`target_resolution_status`/`target_resolution_stage`에 남긴다. 원래 등록 ID·IP·포트는
보존하고 연결 근거에 ID 관계인지 등록 IP 관계인지 명시한다. 원본 응답·키·암호·
Instance metadata/userdata는 저장하지 않는다. 연결은 실제 트래픽 도달성 검증이 아니다.

가상 검증:
```sh
python scripts/validate_scenarios.py --ai --case nlb-backends --output /tmp/oci-lenz-nlb-backends
```

## 화살표 가독성과 공간 사용

새 구성도에는 서비스 공통 화살표 규칙 v2를 적용한다. 연결된 항목/분기 행 사이
72px, 네트워크 통로 96px를 권장하고 같은 출발점의 분기는 행 버스 또는 측면
버스로 정리한다. 서로 다른 출발점의 화살촉을 분리하며 아이콘/라벨 근처에는
정상 진입 구간을 둔다. 캔버스가 커져도 실제로 연결 가독성이 좋아지는 쪽을
우선한다. 필요 없는 빈 컨테이너나 카드 자체를 크게 만드는 것은 개선이 아니다.

`validation.json`의 품질 v5는 다음 항목을 추가로 확인한다.
- `connector_clearance_shortfall`: 연결 통로 부족
- `fanout_row_obstructions`: 앞선 대상 뒤로 좁게 겹친 분기 행
- `crowded_arrowheads`: 서로 다른 출발점의 화살촉 혼잡
- `short_arrow_shafts`: 너무 짧은 끝 진입 구간

이전 `--reuse-layout`은 위치를 보존하고 새 라우터/품질 검사만 적용하므로 좁은
배치의 문제가 남을 수 있다. 공간까지 확보하려면 기존 snapshot으로 새 AI 배치를
생성한다. 새 규칙을 위해 실제 OCI를 다시 조회할 필요는 없다. 관계나 부모를
바꾸거나 선을 숨겨 가독성을 개선하지 않는다. 코드 품질과 AI 시각 검토는 별도
결과이며 needs_review를 통과로 표시하지 않는다.

여백 보정 시 `validation.json`의 quality v6 `unused_boundary_area_ratio`와
`design_feedback`의 `unused_boundary_space`를 확인한다. `bounds`와 `trim`은
현재 자식과 선 경로를 보존할 수 있는 경계 축소 지침이다. 기존 배치를
몰래 재배치하지 않으며 `--reuse-layout`은 저장된 위치를 그대로 재생한다.
새 AI 생성의 시각 검토는 먼저 바깥 여백을 줄이고 연결 통로·화살표 구조가
퇴행한 수정안은 거부한다. 지침만으로 시각 품질 통과를 보증하지 않는다.

각 Draw.io 페이지와 PNG 하단에는 다음 검증 안내가 표시된다.
“AI를 활용해 생성한 구성도입니다. 실제 OCI 리소스 및 설정과 대조·검증한 후 사용해 주세요.”
안내는 편집 가능한 텍스트이며 프레임/연결선 밖에 배치된다. AI provider가
확인되지 않은 진단/수동 배치에는 “자동 생성된 구성도입니다.”로 구분한다.
기존 파일을 수정하지는 않으며 다시 draw하면 새 안내가 포함된다.

## OKE 네트워크 표시

선택 컴파트먼트의 ListClusters/GetCluster와 클러스터별 ListNodePools/GetNodePool로
네트워크 필드만 수집한다. 공식 Container Engine for Kubernetes 아이콘(74번)을
사용하며 Endpoint Subnet에서 클러스터명, OKE API Endpoint, 관측 IP를 표시한다.
Subnet을 확인하지 못하면 확인된 VCN 또는 실제 컴파트먼트에 OKE Cluster 아이콘과
이름만 표시한다. API Endpoint 위치가 Oracle 관리 Control Plane의 물리적 위치를
뜻하지 않는다. IPv4/IPv6 Endpoint는 IP만 저장하며 URL·인증정보·호스트명은 저장하지 않는다.

기존 Compute 워커는 중복 생성하지 않는다. Node Pool은 네트워크 근거 메타데이터로
보존하며 별도 프레임/화살표를 만들지 않는다. VCN-native CNI의 Pod Subnet ID가
같은 VCN의 수집된 Subnet과 정확히 일치하면 제목에 `OKE Pod Subnet` 역할을 표시합니다. Subnet 이름과 CIDR은 유지합니다.
Flannel, 미확인 Subnet, Virtual Node/Pod/Service/Ingress 등은 추측하지 않는다.
LB/NLB와 게이트웨이 연결은 기존 실제 백엔드/Route Rule 근거만 사용한다.

가상 예제: `oci-lenz sample --scenario oke --output /tmp/oci-lenz-oke`, 이후
`oci-lenz draw --snapshot /tmp/oci-lenz-oke/snapshot.json --output /tmp/oci-lenz-oke-diagram`.
새 OKE 정보 수집에는 collect를 다시 실행하고 새 인벤토리의 배치를 생성한다.
Kubeconfig·Kubernetes API·SSH·태그/노드 메타데이터·OIDC 정보는 수집하지 않는다.

## 조회 범위 밖 Remote Peering 리전 표시

로컬 RPC 응답의 `peer_region_name`이 현재 리전과 다르고 유효한 리전 이름이면,
범위 밖 피어 참조를 별도 `OCI Region / ap-tokyo-1` 같은 박스 안의
`Remote Peering 연결 대상`으로 표시한다. 외부 박스는 조회 리전 박스와 같은
배경의 독립 경계이며, 동일 리전 참조는 묶고 서로 다른 피어 연결점은 유지한다.
공식 RPC 아이콘과 점선은 로컬 API가 참조한 연결을 뜻한다. 상대 VCN·DRG의
이름이나 내부 구성, 통신 도달성을 확인했다는 뜻이 아니다.

추가 리전/컴파트먼트 API 호출은 없다. 기존 스냅샷에 RPC 필드가 있으면
재수집 없이 사용할 수 있다. 리전이 없거나 현재 리전과 같음/충돌/잘못된 값이면
기존 미확인 표시를 유지한다. 이미 관측된 피어는 중복 생성하지 않는다.
LPG 등 일반 미조회 대상은 범위 밖으로 추론하지 않는다. 원본 인벤토리와
관계·근거는 유지하며 외부 경계와 연결점은 다이어그램 전용 표현이다.

외부 리전 박스가 새로 생기는 스냅샷은 배치 구조가 바뀌므로 처음에는
`--reuse-layout` 없이 새 AI 배치를 생성한다. 이후 저장한 배치는 재사용할 수 있다.
가상 예제: `oci-lenz sample --scenario remote-regions --output /tmp/remote-regions`.
공식 필드 근거: [RemotePeeringConnection](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/core/models/oci.core.models.RemotePeeringConnection.html).

## LPG 아이콘과 연결선 접점

LPG는 Oracle 공식 Local VCN Peering 그림의 청록색 원형 라우팅 심볼을 사용하며
이름은 아이콘의 native 라벨로 표시한다. 라이브러리 entry 30의 벡터를 사용하지만
리소스는 LPG 그대로이며 실제 VCN 소속과 API 관계를 유지한다.
과거 LPG 태그 배치는 아이콘 높이가 추가되어 `--reuse-layout` 대신 새 배치 생성이
필요하다. 콘솔 Network Visualizer의 보라색 LPG SVG는 사용하지 않는다.
공통 접점 규칙은 중앙 측면에 한해 8px 이내의 작은 높이 차이를 흡수하며,
분기별 독립 진입점과 장애물 회피는 유지한다. 큰 높이 차이는 직각 경로로 연결한다.
이 규칙은 짧은 직각 꺾임을 줄이는 보정이다. 실제 사선 여부는 원본 좌표와
Draw.io의 SVG 출력에서 별도로 확인하며, PNG의 시각적 기울기 원인을 추측해
직선이라고 단정하지 않는다.

LPG 간 peer_id 연결에는 별도 텍스트 상자가 아닌 native edge label로
`Local Peering`을 선 중앙에 얹는다. 배경으로 라벨 뒤의 선을 가리며, 같은
LPG 쌍의 양방향 API 참조에는 한 문구만 표시한다. 리소스·관계는 삭제하지 않는다.

## VCN 경계의 게이트웨이 표시

IGW·NAT Gateway·Service Gateway는 내부 서버처럼 보이지 않도록 VCN 오른쪽
테두리에 아이콘 중심을 맞춰 세로로 모은다. 군집은 오른쪽 아래에 가깝게 두고
이름은 아이콘 아래에 유지한다. 아이콘·라벨 뒤의 테두리는 배경으로 가린다.
이는 그림 표현이며 실제 `vcn_id`, 부모·API 관계와 수집 범위는 바꾸지 않는다.

이 세 유형에서 실제 VCN이 수집된 경우에만 경계 걸침을 허용한다. Subnet·Compute
등의 일반 경계 검증은 유지하며, 바깥으로 나온 반쪽도 컴파트먼트 안에 들어가야
한다. 이웃 VCN/리소스와 겹치거나 제목을 침범하면 배치 수정 대상으로 처리한다.
확인되지 않은 VCN에 임의로 붙이지 않는다. 모든 페이지에 같은 규칙을 사용한다.
이전 내부 배치는 구조 규칙이 달라 `--reuse-layout` 없이 새 배치를 생성해야 하며,
새 배치로 생성한 이후에는 같은 snapshot/layout으로 재실행할 수 있다.

## 여러 리전과 컴파트먼트를 함께 수집

```sh
oci-lenz collect --profile READONLY \
  --region ap-seoul-1 --region ap-tokyo-1 \
  --compartment-id COMPARTMENT_A_OCID --compartment-id COMPARTMENT_B_OCID \
  --output /local/private-multi-region/inventory
oci-lenz draw --snapshot /local/private-multi-region/inventory/snapshot.json \
  --output /local/private-multi-region/diagrams
```

위 명령은 두 리전 × 두 컴파트먼트, 총 네 조합만 수집한다. 구독 리전이나
하위 컴파트먼트를 자동으로 전부 수집하지 않는다. 같은 프로필/테넌시를 사용하며
API 페이지네이션·읽기 전용 권한·재시도와 최소 저장 필드는 기존과 동일하다.
호출량은 선택한 조합 수에 따라 늘어난다. `coverage.json`은 리전·컴파트먼트·API별
성공 0건과 실패/권한 부족을 구분한다.

여러 리전의 결과는 하나의 `snapshot.json`과 테넌시명·날짜가 붙은 Draw.io/PNG 쌍으로
출력된다. 각 리전은 별도 프레임이며, 전역 컴파트먼트가 각 리전 안에서 반복 표시돼도
새 컴파트먼트가 만들어지거나 인벤토리를 복제한 것이 아니다. 동일 OCID는 하나의
리소스로 유지한다. 두 리전이 동일한 전역 Edge WAF 정책을 반환하면 조회 리전을
`observed_regions`에 모두 기록하고 두 리전 프레임 바깥에 한 번 표시한다.
다른 리전의 동일 ID는 이 경우를 제외하고 충돌로 거부한다.

양쪽 RPC가 수집되면 실제 `peer_id` 연결을 표시한다. 미조회 피어의 리전이 로컬
응답에서 확인되고 그 리전도 선택 범위라면 해당 리전 안에 미조회 참조를 표시한다.
범위 밖 리전은 기존 외부 리전 참조로 유지하며 실제 VCN·DRG를 추측하거나 추가
조회하지 않는다. 같은 IP가 있어도 수집된 VCN/ID 근거 없이 리전을 넘겨 매칭하지 않는다.
서비스 그룹은 사용자가 명시한 경우에만 적용하고, 여러 리전에 걸친 그룹은 같은
사용자 라벨의 리전별 패널로 나눈다.

단일 `--region` 명령과 기존 `scope.region` 스냅샷은 그대로 지원한다. 복수 리전의
새 스냅샷은 `scope.regions`와 리소스별 `region`을 저장한다. 기존 단일 리전의 저장
AI 배치는 새 다중 리전 인벤토리에 이식하지 말고 새 배치를 생성해야 한다.

실제 OCI 없이 재현하려면:

```sh
oci-lenz sample --scenario multi-region --output /local/synthetic-multi/inventory
oci-lenz draw --snapshot /local/synthetic-multi/inventory/snapshot.json \
  --output /local/synthetic-multi/diagrams
```

`--no-ai`는 진단 배치이고, 기본 명령은 기존 Draw.io 스킬/공식 아이콘/AI 배치 경로를 사용한다.
