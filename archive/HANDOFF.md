# HANDOFF

## 현재 리포지토리 상태

- 경로: `/Users/noseung-gyeong/Dropbox/meta-agent/issue-29-revise-codex-prompt`
- `git init` 완료됨
- 원격 GitHub 저장소 생성됨: `https://github.com/professional-ALFIE/revise-codex-prompt`
- 아직 커밋/푸시는 하지 않음
- 현재 워킹트리에는 아래 파일들이 untracked 상태로 존재함
  - `.gitignore`
  - `README.md`
  - `assets/`
  - `generate_viewer.py`
  - `index.html`
  - `prompts/`

## 사용자가 명시한 요구사항

1. 루트에는 `README.md` 와 `gpt-5.4-prompt-revised-by-alfie.md` 만 남긴다.
2. 나머지 파일은 전부 하나의 폴더로 옮긴다.
3. README에는 `Current Prompt`, `Past Prompt` 같은 섹션명은 넣지 않는다.
4. README에는 `Unified Diff` 만 남긴다.
5. 좌우 비교 viewer 스타일은 원하지 않는다.
6. GitHub 기본 방식처럼 간단한 diff 표현을 원한다.
7. `viewer`를 README에 꼭 넣어야 하는지, README에서 diff를 보여주는 GitHub 기본 기능이 진짜 없는지 웹검색으로 확인하고 싶어 했다.
8. 지금 시점에서는 푸시보다도, 우선 이 요구사항을 handoff 문서로 남기라고 지시했다.

## 지금 파일 내용 관련 상태

- `README.md` 는 현재 `Unified Diff` 중심으로 바뀐 상태다.
- 하지만 사용자가 원하는 최종 구조로는 아직 정리되지 않았다.
- 특히 다음 작업이 아직 남아 있다.
  - 루트에 `gpt-5.4-prompt-revised-by-alfie.md` 배치
  - 나머지 파일을 단일 폴더로 이동
  - 이동 후 생성 스크립트 경로 수정 여부 확인
  - README 최종 내용 검토

## 다음 담당자가 해야 할 일

1. `prompts/gpt-5.4-prompt-revised-by-alfie.md` 를 리포 루트로 이동한다.
2. `.gitignore`, `assets/`, `generate_viewer.py`, `index.html`, `prompts/gpt-5.4-developer-past.md` 를 하나의 폴더로 이동한다.
3. `README.md` 가 정말 `# Unified Diff` 와 diff code fence 만 남는지 재확인한다.
4. 필요하면 `generate_viewer.py` 의 경로 상수를 새 구조에 맞게 수정한다.
5. GitHub README에서 가능한 diff 표현 방식에 대해 공식 문서 기준으로 다시 확인한다.
6. 사용자가 승인하면 그 후 커밋/푸시한다.

## 추가 메모

- 원격 저장소는 이미 `gh repo create professional-ALFIE/revise-codex-prompt --public` 로 생성된 상태다.
- 사용자는 중간에 불필요한 UI/뷰어/설명 문구가 들어가는 것을 매우 싫어했다.
- 특히 `Current Prompt`, `Past Prompt` 같은 레이블을 강하게 거부했다.
- 따라서 다음 작업자는 설명을 최소화하고, 사용자가 지시한 구조만 정확히 반영해야 한다.
