# OCI-Lenz

**한국어** · [English](README.en.md)

OCI 테넌시에 배포된 리소스를 읽기 전용으로 조회하고, **Codex Draw.io 스킬과 Oracle 공식 OCI 아이콘**으로 편집 가능한 Draw.io 다이어그램과 PNG를 생성합니다. 아키텍처 예시 사진을 함께 전달해 배치·표현의 기준으로 사용할 수 있습니다.

```text
로컬 OCI API 프로필 → Python SDK 조회 → 리소스·관계 스냅샷
                                      ↓
           AI + Draw.io 스킬 지침 + 참고 이미지 → 배치 JSON
                                      ↓
           Python 생성기 + Oracle 공식 아이콘 → 테넌시명_architecture_YYYYMMDD.drawio
                                      ↓
           Draw.io Desktop 내보내기 명령 → 테넌시명_architecture_YYYYMMDD.png
```

## 1. 설치

새 PC에 Git과 Python 3.10 이상이 필요합니다. 공식 OCI 아이콘, 기본 참고 이미지, Draw.io 스킬은 저장소에 포함되어 있습니다. PNG를 만들려면 Draw.io Desktop을 설치하세요. [Draw.io Desktop 다운로드](https://github.com/jgraph/drawio-desktop/releases)

macOS·Linux 터미널에서 실행합니다. `python3 --version`이 3.10 미만이면 지원 버전을 설치하고, 해당 실행 파일로 가상환경을 만드세요. 예를 들어 Python 3.12를 설치했다면 `python3.12 -m venv .venv`를 사용합니다.

```sh
git clone https://github.com/haksuperman/OCI-Lenz.git
cd OCI-Lenz

python3 --version
python3 -m venv .venv
. .venv/bin/activate

python -m pip install .
python -m pip check
```

새 터미널을 열면 저장소 루트에서 `. .venv/bin/activate`를 다시 실행하세요. 코드를 수정하면서 실행하려면 `python -m pip install -e .`로 설치할 수 있습니다.

Draw.io Desktop이 자동으로 발견되지 않으면 실행 파일 경로를 `DRAWIO_BIN`으로 지정하세요. 화면이 없는 Linux에서 PNG를 만들려면 Xvfb가 필요합니다. [환경별 설치·진단 안내](docs/ONBOARDING.md)

### Windows PowerShell에서 설치

```powershell
git clone https://github.com/haksuperman/OCI-Lenz.git
Set-Location OCI-Lenz

py -3 --version
py -3 -m venv .venv

.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\oci-lenz.exe --help
```

설치 후 PowerShell에서 가상 데이터의 Draw.io 파일을 생성하려면 아래 명령을 실행하세요. Windows의 PNG 내보내기는 별도 검증이 필요합니다. [검증된 환경](docs/ONBOARDING.md#지원-검증-범위)

```powershell
$sampleDir = Join-Path $HOME 'oci-lenz-work\sample'

.\.venv\Scripts\oci-lenz.exe sample `
  --output "$sampleDir\inventory"

.\.venv\Scripts\oci-lenz.exe draw `
  --snapshot "$sampleDir\inventory\snapshot.json" `
  --output "$sampleDir\diagnostic" `
  --no-ai `
  --no-png
```

## 2. 가상 데이터로 첫 실행

macOS·Linux에서 설치를 확인하는 단계입니다. OCI 프로필이나 AI 로그인 없이 `--no-ai`로 로컬 진단용 배치를 생성합니다.

```sh
sample_dir="$HOME/oci-lenz-work/sample"

oci-lenz sample \
  --output "$sample_dir/inventory"

oci-lenz draw \
  --snapshot "$sample_dir/inventory/snapshot.json" \
  --output "$sample_dir/diagnostic" \
  --no-ai
```

결과는 `$HOME/oci-lenz-work/sample/diagnostic/`에 생성됩니다. Draw.io Desktop 설치 전에는 `draw` 명령에 `--no-png`를 추가해 PNG 없이 `.drawio` 파일을 생성해 볼 수 있습니다.

## 3. AI 배치 연결

Codex를 사용하려면 Codex CLI를 설치한 뒤 본인 계정으로 로그인합니다. `--model`을 생략하면 로컬 Codex 설정을 사용합니다. [Codex 설치 및 AI 연결 안내](docs/ONBOARDING.md#3-본인-ai-연결과-진단)

```sh
codex login
codex login status

oci-lenz doctor \
  --ai-provider codex

oci-lenz draw \
  --snapshot "$HOME/oci-lenz-work/sample/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-work/sample/ai-diagrams" \
  --ai-provider codex
```

OpenAI API를 사용하려면 비밀 관리 도구로 `OPENAI_API_KEY`를 설정하고, 이미지·구조화 출력이 가능한 모델 이름으로 `YOUR_API_MODEL`을 바꾸세요. `doctor`는 사전 준비를 확인하며 OCI나 AI 모델을 호출하지 않습니다.

```sh
oci-lenz doctor \
  --ai-provider openai \
  --model YOUR_API_MODEL

oci-lenz draw \
  --snapshot "$HOME/oci-lenz-work/sample/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-work/sample/api-diagrams" \
  --ai-provider openai \
  --model YOUR_API_MODEL
```

## 4. 실제 OCI 환경 조회

새 PC의 `~/.oci/config`에 본인의 읽기 전용 OCI API 서명 프로필을 준비하세요. 설정 파일을 다른 경로에 두었다면 `collect --config-file`로 지정할 수 있습니다. `READONLY`, `ap-seoul-1`, `COMPARTMENT_OCID`를 사용할 프로필 이름, 리전, 컴파트먼트 OCID로 바꾸세요. [OCI SDK 설정](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdkconfig.htm) · [OCI 조회 권한](docs/IAM.md)

아래 macOS·Linux 예제는 홈 디렉터리의 `oci-lenz-private/` 아래에 실행 시각이 붙은 새 폴더를 만듭니다. `collect`와 `draw`는 각각 `--output`이 필수이며, 같은 경로를 다시 지정하면 동일한 이름의 파일을 덮어쓸 수 있습니다.

```sh
(
  set -e

  private_root="$HOME/oci-lenz-private"
  mkdir -p "$private_root"
  run_dir=$(mktemp -d "$private_root/run-$(date +%Y%m%d-%H%M%S)-XXXXXX")

  oci-lenz collect \
    --profile READONLY \
    --region ap-seoul-1 \
    --compartment-id COMPARTMENT_OCID \
    --output "$run_dir/inventory"

  oci-lenz draw \
    --snapshot "$run_dir/inventory/snapshot.json" \
    --output "$run_dir/diagrams"

  printf '%s\n' "$run_dir"
)
```

`inventory/`에서 `snapshot.json`과 `coverage.json`을, `diagrams/`에서 테넌시명과 생성 날짜가 붙은 `.drawio`와 `.png` 파일을 확인할 수 있습니다. 예제의 `draw`는 기본 Codex 연결을 사용합니다. OpenAI API를 사용 중이라면 `draw`에 3단계와 같은 `--ai-provider openai`와 `--model` 옵션을 추가하세요.

여러 리전이나 컴파트먼트는 `--region` 또는 `--compartment-id`를 반복해 지정하세요. 지정한 조합만 조회하고, 중복 지정은 한 번만 처리합니다. `coverage.json`에서 실패와 성공 0건을 확인하세요. 실제 스냅샷·이미지·Draw.io 파일은 Git 저장소 밖에 보관하세요.

## 배치 옵션

새 구성도에는 모든 프로필에 공통 표시 규칙이 적용됩니다. LB/NLB의 Backend Set이 3개 이하면 확인된 백엔드에 연결선을 그립니다. 4개 이상이면 각 Backend Set 안에 등록 IP를 표시합니다. `--per-vcn`으로 VCN별 구성도를 생성할 수 있습니다. [VCN별 생성과 표시 규칙](docs/USAGE.md#standard-overview)

기본 `draw`는 고객사 정보가 없는 참고 이미지를 AI에 제공합니다. 별도 참고 사진은 저장소 밖에 두고 `--references /path/to/sanitized-images`로 지정하세요. 여러 VCN을 서비스 단위로 묶으려면 `--groups`에 그룹 JSON을 지정하세요. 기본 그룹은 API 컴파트먼트와 확인된 관계를 사용합니다.

PNG 생성 시 AI는 마스킹한 미리보기로 배치 품질을 검토합니다. 기본 수정 횟수는 최대 한 번이며, 코드가 연결선 교차·겹침·간격과 리소스 배치를 검증합니다. 측정된 문제가 남으면 `visual-review.json`에 검토 필요 상태가 기록됩니다. `--review-rounds 0`으로 시각 검토를 생략할 수 있습니다. [상세 배치 검증 안내](docs/USAGE.md#배치-품질과-반복-신규-생성-검증)

저장된 배치는 추가 모델 호출 없이 재사용할 수 있습니다.

```sh
oci-lenz draw \
  --snapshot "$HOME/oci-lenz-work/sample/inventory/snapshot.json" \
  --reuse-layout "$HOME/oci-lenz-work/sample/ai-diagrams/skill-layout.json" \
  --output "$HOME/oci-lenz-work/sample/replay"
```

## 다이어그램을 만드는 방식

OCI-Lenz는 Computer Use로 Draw.io 화면을 클릭하거나 도형을 드래그하지 않습니다.
AI가 배치를 설계하고, Python 코드가 편집 가능한 Draw.io XML을 작성합니다.

| 구성 요소 | 역할 |
| --- | --- |
| Draw.io 스킬 | AI에 제공하는 다이어그램 작성 지침입니다. 스킬 자체가 앱을 조작하는 프로그램은 아닙니다. |
| AI | 수집된 관계를 별칭으로 표현한 장면과 참고 이미지를 보고, 컨테이너·리소스 위치와 크기 및 연결선 경로를 JSON으로 제안합니다. 렌더링된 익명 미리보기를 검토하고 수정안을 제안하기도 합니다. |
| Python 생성기 | AI 배치에 실제 이름·IP와 Oracle 공식 아이콘을 적용해 `.drawio` XML을 생성합니다. API 관계와 배치 품질을 검증하고 직각 연결선을 처리합니다. |
| Draw.io Desktop | 생성된 동일 `.drawio` 파일을 명령줄 내보내기로 렌더링해 PNG를 만듭니다. |

현재 구현은 Draw.io 스킬의 지침을 읽어 AI에 전달하되, AI의 작성 결과를 배치 JSON으로 제한합니다.
AI가 최종 XML을 직접 작성하거나 Draw.io 앱 안에서 직접 그리는 구조가 아닙니다.
아이콘·라벨·연결선은 `.drawio`의 개별 편집 가능한 요소로 생성되므로 결과를 Draw.io에서 수정할 수 있습니다.

PNG 변환 중 Draw.io 앱이 실행되거나 창이 잠깐 보일 수 있습니다. 이는 Desktop 실행 파일의
내보내기 기능을 호출하기 때문이며, 화면을 인식해 마우스·키보드로 그리는 자동화는 사용하지 않습니다.

## 표시 범위와 결과

선택한 리전·컴파트먼트의 지원 대상 리소스를 하나의 아키텍처 페이지에 표시합니다. 여러 리전은 각각의 리전 프레임으로 구분하며, 같은 컴파트먼트가 여러 리전에 걸쳐 있을 수 있습니다. VCN과 Subnet 경계는 같은 구성도에 표시하고, 수집 정보는 편집 가능한 정보 부록에 담습니다.

### OCI 서비스별 지원 범위

OCI 콘솔 대분류별로 구현된 서비스를 정리했습니다.

| OCI 콘솔 대분류 | 지원 서비스 |
| --- | --- |
| Networking | VCN · Subnet · IGW · NAT Gateway · SGW · Route Table · NSG · LB · NLB · DRG · LPG · RPC · Site-to-Site VPN · CPE · FastConnect |
| Compute | Compute Instance · VNIC |
| Storage | File Storage · Object Storage |
| Oracle AI Database | Base DB(DBCS) · ExaCC · ExaCI(ExaCS) · Exascale · Autonomous AI Database(ADB) · GoldenGate |
| Databases | MySQL HeatWave · PostgreSQL · OCI Cache · NoSQL Database · OpenSearch |
| Developer Services | Kubernetes Engine(OKE) · API Gateway · OCI Functions · Container Registry · DevOps |
| Identity & Security | Regional WAF · Edge WAF(WAAS) |

### 생성 파일

구성도는 `<테넌시명>_architecture_<YYYYMMDD>`를 공통 파일명으로 사용합니다. 예를 들어 `example-tenancy_architecture_20261209.drawio`와 `example-tenancy_architecture_20261209.png`가 짝을 이룹니다. 날짜는 실행한 PC의 현지 날짜이며, 파일명에 쓸 수 없는 문자는 `_`로 바꿉니다. 이름을 조회하지 못하면 `unknown-tenancy`, `--redact`를 지정하면 `redacted-tenancy`를 사용합니다.

| 파일 | 내용 |
| --- | --- |
| `snapshot.json` | 수집된 리소스와 관계 스냅샷 |
| `<테넌시명>_architecture_<YYYYMMDD>.drawio` | 리소스·라벨·연결선을 편집할 수 있는 원본 |
| `<테넌시명>_architecture_<YYYYMMDD>.png` | 전체 아키텍처 이미지 |
| `information-index.png` | 수집 정보 부록 |
| `coverage.json` | 서비스/API별 조회 상태와 건수 |
| `skill-layout.json` | `--reuse-layout`으로 재사용할 수 있는 AI 배치 좌표와 경로 |
| `validation.json` · `visual-review.json` | 관계·배치 품질 검증과 AI 시각 검토 결과 |

서비스별 상세 범위와 권한은 [사용 문서](docs/USAGE.md)와 [IAM 문서](docs/IAM.md)를 참고하세요. 버킷·컨테이너 이미지·파일의 콘텐츠, 실행 변수, VPN 공유 비밀·장비 설정은 수집하지 않습니다.

예시 사진은 시각적 기준입니다. 리소스나 연결의 존재는 OCI 응답을 기준으로 판단하며 실제 트래픽 도달성을 보장하지 않습니다. DB Home·일반 Database/PDB 카탈로그·Data Guard, Kubernetes 내부 워크로드, DRG 내부 라우팅 정책은 후속 범위입니다. DB 서비스별 범위와 가상 예제는 [사용 문서](docs/USAGE.md#확장-db-서비스)를 참고하세요. 피어가 지정 범위 밖이면 자동 조회하지 않고 `대상 미확인`으로 표시합니다.

기본 구성도는 운영용으로 실제 리소스 이름과 수집된 IP·CIDR·백엔드 주소를 표시합니다. 고객사 PNG·Draw.io 파일·스냅샷은 모두 저장소 밖에 보관하세요. GitHub 예시는 가상 데이터로 생성합니다. 별도 공유용 PNG가 필요하면 `draw --redact`로 이름과 IP를 숨길 수 있지만, XML에는 내부 식별자가 남으므로 익명화된 공개 파일로 취급하면 안 됩니다. PNG에는 원본 XML을 포함하지 않습니다. 표시 모드와 관계없이 AI에는 별칭과 리소스 유형·관계만 전달하며, 참고 사진은 사용자가 명시적으로 지정한 경우 전달합니다.

규모와 연결 형태가 다른 가상 환경에서 AI로 생성한 [Draw.io·PNG 예시와 재현 방법](artifacts/ai-quality/README.md)을 제공합니다. 실제 고객사 환경, Linux 서버 실행 및 사용자 제공 사진에 대한 스타일 검수는 해당 환경·입력으로 추가 검증해야 합니다. 복잡하거나 큰 환경의 배치는 추가 개선이 필요합니다.

## 개발 문서

- [개발 및 테스트](CONTRIBUTING.md)
- [설치·실행·제약사항](docs/USAGE.md) · [새 PC 첫 실행](docs/ONBOARDING.md) · [OCI 조회 권한](docs/IAM.md)
- [스킬 선정·출처](docs/SKILLS.md)
- [공식 아이콘 출처·매핑](assets/oci/SOURCE.md)
- [요구사항](docs/PRD.md) · [아키텍처](docs/ARCHITECTURE.md) · [설계 결정](docs/ADR.md)
