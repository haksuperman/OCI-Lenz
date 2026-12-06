# 검증 결과

- 전체 회귀: `.venv/bin/python -m unittest discover -s tests -v` — 505개 통과.
- 마지막 CLI 조합 검증 강화 후 복수 리전·기존 컴파트먼트 테스트 17개 통과. 리전 2개 × 컴파트먼트 2개만 호출하고, 한 장에 컴파트먼트 프레임 4개를 생성한다.
- `scripts/execute.py 79-multi-region-scope --check`, `scripts/execute.py 0-harness-check --check`, `git diff --check` 통과.
- 테스트를 먼저 추가하고 구현 전 실패를 확인했다. 기존 단일 리전 테스트의 모의 응답 scope를 요청 리전과 일치하도록 수정했다. AC와 executor는 변경하지 않았다.
- SDK 반환 순서 변경 시 통합 리소스 순서가 동일하고, 중복 플래그는 중복 호출하지 않는다. 중복 OCID의 상충 리전, 소속 메타데이터 누락·변조, 빈 성공/실패, 같은 IP의 리전별 분리, 실제/미조회 RPC, 명시 서비스 그룹의 리전별 부모를 검사했다.

## 가상 산출물

- `oci-lenz sample --scenario multi-region`으로 서울·도쿄 가상 snapshot 생성.
- Codex AI 배치 1회로 `ai-diagrams/architecture.drawio`, `architecture.png`, `coverage.json` 생성. 시각 재검토 반복은 0회로 실행했다.
- Draw.io Desktop으로 같은 XML을 PNG로 내보내고 1634×867 이미지를 직접 확인했다. 두 리전, VCN/Subnet, 공식 리소스 아이콘, LB 백엔드와 리전 간 RPC 연결을 확인했으며 아이콘 누락·잘림은 보이지 않았다.
- native XML 검증 및 저장된 `skill-layout.json` 재생 결과가 원본 XML과 정확히 일치했다. PNG 청크 CRC 정상, 텍스트 메타데이터 없음.
- 겹침·비직교 선분·미처리 교차·연결선 중첩·화살표 정렬 오류는 0. 연결선 최소 여유 간격 부족 6px로 품질 상태는 `needs_review`이며, 이를 통과로 바꾸거나 AI 좌표를 수동 교체하지 않았다.
- editable 설치 후 저장소 밖 `/tmp`에서 실제 console entry point로 sample과 `draw --no-ai --no-png --detail-pages`도 완료했다. 진단용 배치는 AI 품질 검증을 대신하지 않는다.
- 재현 명령은 `docs/USAGE.md`에 정리했다.

위 산출물과 배치 품질 수치는 가상 시나리오의 검증 결과다.
