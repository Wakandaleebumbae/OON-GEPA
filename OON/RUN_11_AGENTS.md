# MarqStack 11 에이전트 통합 실행 프롬프트

## 한 줄 명령 (터미널)

`OON` 폴더에서:

```bash
./marqstack-run.sh <프로젝트명> [existing|new] [맥락 ...]
```

- **기존 제품 개선**: `./marqstack-run.sh my-brand existing A사 스킨케어 리뉴얼`
- **신제품**: `./marqstack-run.sh my-launch new 무선 이어폰 론칭`
- 맥락을 생략하면 기본 문구가 들어가고, `{프로젝트명}_MARQSTACK_PROMPT.txt`에 동일 프롬프트가 저장됨.

동작: 프롬프트를 파일로 저장 → **`claude` CLI가 PATH에 있으면** `claude -p`로 비대화형 실행 → 없으면 macOS에서 클립보드 복사(실패 시 저장 파일 사용).

---

Claude Code / Cursor에서 아래 블록을 **한 번에 붙여넣어** 실행할 수도 있습니다.  
`{프로젝트명}`과 `[브랜드/제품 맥락]`만 바꿉니다.

---

## 통합 실행 (기존 제품 개선 시나리오)

```
프로젝트 폴더 `{프로젝트명}`에서 MarqStack 11 에이전트 전체 Growth Sprint를 끝까지 실행해줘.
맥락: [브랜드/제품 맥락]

다음 순서와 에이전트를 사용하고, 각 단계 산출물은 CLAUDE.md의 폴더 규칙에 맞게 저장해줘.

1) Use the nexus-orchestrator to set strategic vision, KPIs, and scope for this run.
2) Use the market-pulse-diagnostician to analyze current brand and market status.
3) Use the build-forge-developer to analyze existing product performance and improvement areas.
4) Use the story-lab-planner to develop updated brand concept and storytelling from diagnosis + product insights.
5) In parallel: Use the growth-spark-manager for SNS/content strategy; Use the price-quant-strategist for pricing; Use the live-cast-specialist for live commerce strategy — 각각 StoryLab·BuildForge·MarketPulse 결과를 입력으로 사용.
6) Sequentially: Use the persona-lab-simulator for customer reactions; Use the journey-map-manager for CX/journey; Use the recall-ai-designer for brand memory — 앞 단계 산출물을 반영.
7) Use the sync-ops-orchestrator to integrate all specialist outputs into one execution plan under orchestration/execution_plans/.
8) Use the nexus-orchestrator to finalize integrated strategy and produce the final narrative report (30+ pages, 음/슴 체, 1문장 2줄 이내) under final_output/.

완료 후 `00_READ_ORDER.md` 생성으로 읽기 순서를 정리해줘.
```

---

## 통합 실행 (신제품 개발 시나리오)

```
프로젝트 폴더 `{프로젝트명}`에서 MarqStack 11 에이전트 전체 Growth Sprint(신제품)를 끝까지 실행해줘.
맥락: [브랜드/제품 맥락]

1) Use the nexus-orchestrator to set strategic vision, KPIs, and scope for new product launch.
2) Use the market-pulse-diagnostician to analyze market opportunities and customer needs.
3) Use the build-forge-developer to design new product concept and development strategy.
4) Use the story-lab-planner to create brand narrative for the new product.
5) In parallel: Use the growth-spark-manager for launch promotion; Use the price-quant-strategist for new product pricing; Use the live-cast-specialist for live commerce launch strategy.
6) Sequentially: Use the persona-lab-simulator; Use the journey-map-manager; Use the recall-ai-designer — 앞 단계 산출물 반영.
7) Use the sync-ops-orchestrator to integrate into one execution plan.
8) Use the nexus-orchestrator to finalize integrated strategy and final report under final_output/.

완료 후 `00_READ_ORDER.md` 생성으로 읽기 순서를 정리해줘.
```

---

## 11 에이전트 대응표

| # | 에이전트 (호출명) |
|---|-------------------|
| 1 | `nexus-orchestrator` |
| 2 | `sync-ops-orchestrator` |
| 3 | `build-forge-developer` |
| 4 | `market-pulse-diagnostician` |
| 5 | `story-lab-planner` |
| 6 | `growth-spark-manager` |
| 7 | `price-quant-strategist` |
| 8 | `live-cast-specialist` |
| 9 | `persona-lab-simulator` |
| 10 | `journey-map-manager` |
| 11 | `recall-ai-designer` |

통합 실행에서 Nexus는 시작(방향·KPI)과 마지막(최종 보고)에 두 번 쓰이며, SyncOps는 실행 계획 통합 단계에서 사용합니다.
