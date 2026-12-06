# 상위 프로젝트 출처

**한국어** · [English](en/UPSTREAM.md)

- [원본 저장소](https://github.com/jha0313/harness_framework)
- 검토한 리비전은 `da676bc689f10f6db38ff194cf25e983f59ac231`입니다.
- `CLAUDE.md`, `.claude/commands/harness.md`, `.claude/settings.json`, `scripts/execute.py`, `scripts/test_execute.py`와 문서 템플릿을 검토했습니다.

단계와 스텝 단위의 작업 절차를 Codex에 맞춰 다시 구현했습니다. 검토한 원본 트리에 `LICENSE` 파일은 없었으므로 상위 프로젝트의 라이선스는 명시하지 않습니다.

<a name="changes"></a>
## 주요 변경점

- `CLAUDE.md`를 `AGENTS.md`로 옮기고, 슬래시 명령 절차를 `docs/HARNESS.md`에 기록했습니다.
- Claude CLI에서 Codex exec로 전환했습니다. `workspace-write`, 임시 실행, 표준 입력 프롬프트, JSON Schema로 제한한 상태, 제한 시간을 사용합니다.
- 실행기가 상태를 기록하고 AC의 인수 배열을 별도로 실행합니다.
- 순차 스텝, 타임스탬프, 재개, 최대 세 번의 시도, 차단 상태와 상위 인덱스를 유지합니다.
- 권한 우회, 자동 브랜치·스테이징·커밋·푸시, npm 훅과 원문 출력 로그를 제거했습니다.
- 원자적 상태 저장, 단계 잠금, 경로 검증, Python 테스트와 네트워크 없는 가상 단계를 추가했습니다.
