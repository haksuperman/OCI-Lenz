# Draw.io 스킬 출처

**한국어** · [English](en/SKILLS.md)

이 프로젝트는 `jgraph/drawio-mcp`의 공식 Codex Draw.io 스킬을 `.agents/skills/drawio`에 포함합니다. 기준 커밋은 `cfc1b916b9deaa7c78d23d719d4124bd76d2d0bf`이고, 원본 경로는 `plugins/codex/drawio/skills/drawio`입니다. Apache-2.0 라이선스를 함께 제공합니다. Python 다운로드의 인증서 저장소 오류가 발생해 `skill-installer`에서 Git 전송을 사용했으며, 인증서 검증은 유지했습니다.

공식 스킬과 제3자 Draw.io 스킬을 비교한 뒤 네이티브 XML과 Desktop 내보내기를 지원하고 런타임 의존성이 적은 공식 스킬을 선택했습니다. OCI 프로젝트 지침은 XML과 PNG를 함께 보존하며 파일을 자동으로 열지 않습니다. Draw.io 헬퍼는 `oci_lenz/draw.py`에, Codex 배치 호출은 `oci_lenz/cli.py`에 있습니다. 참고 이미지는 배치에 사용하고 리소스와 관계는 API 근거로 결정합니다.
