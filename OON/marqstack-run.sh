#!/usr/bin/env bash
# MarqStack 11 에이전트 통합 실행 — 한 번의 명령으로 프롬프트 생성 후 Claude Code 실행 또는 클립보드 복사
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

usage() {
  echo "사용법: $0 <프로젝트명> [existing|new] [맥락 설명...]" >&2
  echo "예: $0 beauty-2025 existing A사 스킨케어 브랜드 리뉴얼" >&2
  echo "예: $0 gadget-x new 무선 이어폰 신제품 론칭" >&2
  exit 1
}

[[ $# -lt 1 ]] && usage

PROJECT="$1"
shift 1
if [[ $# -ge 1 && ( "$1" == "existing" || "$1" == "new" ) ]]; then
  SCENARIO="$1"
  shift 1
else
  SCENARIO="existing"
fi
CONTEXT="${*:-"(맥락은 채팅에서 보완)"}"

if [[ "$SCENARIO" == "new" ]]; then
  read -r -d '' PROMPT <<EOF || true
프로젝트 폴더 \`${PROJECT}\`에서 MarqStack 11 에이전트 전체 Growth Sprint(신제품)를 끝까지 실행해줘.
맥락: ${CONTEXT}

다음 순서로 에이전트를 사용하고, 산출물은 CLAUDE.md 폴더 규칙에 맞게 저장해줘.

1) Use the nexus-orchestrator to set strategic vision, KPIs, and scope for new product launch.
2) Use the market-pulse-diagnostician to analyze market opportunities and customer needs.
3) Use the build-forge-developer to design new product concept and development strategy.
4) Use the story-lab-planner to create brand narrative for the new product.
5) In parallel: Use the growth-spark-manager for launch promotion; Use the price-quant-strategist for new product pricing; Use the live-cast-specialist for live commerce launch strategy.
6) Sequentially: Use the persona-lab-simulator; Use the journey-map-manager; Use the recall-ai-designer — 앞 단계 산출물 반영.
7) Use the sync-ops-orchestrator to integrate into one execution plan under orchestration/execution_plans/.
8) Use the nexus-orchestrator to finalize integrated strategy and final report (30+ pages, 음/슴 체, 1문장 2줄 이내) under final_output/.

완료 후 \`00_READ_ORDER.md\`로 읽기 순서를 정리해줘.
EOF
else
  read -r -d '' PROMPT <<EOF || true
프로젝트 폴더 \`${PROJECT}\`에서 MarqStack 11 에이전트 전체 Growth Sprint를 끝까지 실행해줘.
맥락: ${CONTEXT}

다음 순서로 에이전트를 사용하고, 산출물은 CLAUDE.md 폴더 규칙에 맞게 저장해줘.

1) Use the nexus-orchestrator to set strategic vision, KPIs, and scope for this run.
2) Use the market-pulse-diagnostician to analyze current brand and market status.
3) Use the build-forge-developer to analyze existing product performance and improvement areas.
4) Use the story-lab-planner to develop updated brand concept and storytelling from diagnosis + product insights.
5) In parallel: Use the growth-spark-manager for SNS/content strategy; Use the price-quant-strategist for pricing; Use the live-cast-specialist for live commerce strategy.
6) Sequentially: Use the persona-lab-simulator; Use the journey-map-manager; Use the recall-ai-designer — 앞 단계 산출물 반영.
7) Use the sync-ops-orchestrator to integrate all outputs into one execution plan under orchestration/execution_plans/.
8) Use the nexus-orchestrator to finalize integrated strategy and final report (30+ pages, 음/슴 체, 1문장 2줄 이내) under final_output/.

완료 후 \`00_READ_ORDER.md\`로 읽기 순서를 정리해줘.
EOF
fi

OUT_FILE="${SCRIPT_DIR}/${PROJECT}_MARQSTACK_PROMPT.txt"
printf '%s' "$PROMPT" > "$OUT_FILE"
echo "프롬프트 저장: $OUT_FILE"

if command -v claude >/dev/null 2>&1; then
  echo "Claude Code CLI로 비대화형 실행 중..."
  claude -p "$PROMPT"
else
  if command -v pbcopy >/dev/null 2>&1; then
    if printf '%s' "$PROMPT" | pbcopy 2>/dev/null; then
      echo "클립보드에 복사함. Cursor/Claude Code 채팅에 붙여넣기(Cmd+V) 하세요."
    else
      echo "(클립보드 복사 실패 — 위 저장 파일을 열어 복사하세요.)"
    fi
  else
    echo "--- 프롬프트 (수동 복사) ---"
    printf '%s\n' "$PROMPT"
  fi
fi
