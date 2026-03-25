#!/usr/bin/env python3
"""MarqStack 산출 MD를 읽어 marqstack_gumi_arirang_dashboard.html 생성."""
from __future__ import annotations

import html
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "marqstack_gumi_arirang_dashboard.html"

SECTIONS: list[tuple[str, str, Path]] = [
    ("MarketPulse", "브랜드·시장 진단", BASE / "diagnosis/brand_analysis/01_market_pulse_brand_diagnosis.md"),
    ("BuildForge", "체험·상품 로드맵", BASE / "product/product_analysis/01_buildforge_experience_product_roadmap.md"),
    ("StoryLab", "스토리·메시지", BASE / "concept/brand_story/01_storylab_narrative_system.md"),
    ("GrowthSpark", "SNS·프로모션", BASE / "promotion/sns_content/01_growthspark_sns_growth_plan.md"),
    ("PriceQuant", "가격·수익", BASE / "strategy/pricing/01_pricequant_pricing_framework.md"),
    ("LiveCast", "라이브·연출", BASE / "livecommerce/scripts/01_livecast_live_strategy.md"),
    ("PersonaLab", "페르소나 시뮬", BASE / "simulation/customer_reactions/01_personalab_persona_simulation.md"),
    ("JourneyMap", "고객 여정 CX", BASE / "experience/customer_journey/01_journeymap_cx_blueprint.md"),
    ("RecallAI", "브랜드 기억", BASE / "memory/brand_design/01_recallai_memory_design.md"),
    ("SyncOps", "통합 실행", BASE / "orchestration/execution_plans/01_syncops_integrated_execution_plan.md"),
    ("Nexus", "최종 통합 전략", BASE / "final_output/nexus_marqstack_integrated_strategy.md"),
]


def bold(s: str) -> str:
    parts = re.split(r"(\*\*.+?\*\*)", s)
    out = []
    for p in parts:
        if p.startswith("**") and p.endswith("**") and len(p) > 4:
            out.append("<strong>" + html.escape(p[2:-2]) + "</strong>")
        else:
            out.append(html.escape(p))
    return "".join(out)


def md_to_html_fragment(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    in_ul = False

    def close_ul():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped == "---":
            close_ul()
            out.append("<hr>")
            i += 1
            continue

        if stripped.startswith("|") and "|" in stripped[1:]:
            close_ul()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().split("|")[1:-1]]
                rows.append(row)
                i += 1
            if not rows:
                continue
            out.append('<div class="table-wrap"><table>')
            header = rows[0]
            out.append("<thead><tr>" + "".join(f"<th>{bold(c)}</th>" for c in header) + "</tr></thead>")
            body_start = 1
            if len(rows) > 1 and all(re.match(r"^[-:]+$", c) for c in rows[1]):
                body_start = 2
            out.append("<tbody>")
            for row in rows[body_start:]:
                out.append("<tr>" + "".join(f"<td>{bold(c)}</td>" for c in row) + "</tr>")
            out.append("</tbody></table></div>")
            continue

        if stripped.startswith("### "):
            close_ul()
            out.append(f"<h3>{bold(stripped[4:])}</h3>")
            i += 1
            continue
        if stripped.startswith("## "):
            close_ul()
            out.append(f"<h2>{bold(stripped[3:])}</h2>")
            i += 1
            continue
        if stripped.startswith("# "):
            close_ul()
            out.append(f"<h1>{bold(stripped[2:])}</h1>")
            i += 1
            continue

        if stripped.startswith("- "):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{bold(stripped[2:])}</li>")
            i += 1
            continue

        if stripped == "":
            close_ul()
            i += 1
            continue

        close_ul()
        out.append(f"<p>{bold(stripped)}</p>")
        i += 1

    close_ul()
    return "\n".join(out)


def build() -> str:
    nav_items = []
    sections_html = []

    for idx, (agent, subtitle, path) in enumerate(SECTIONS, start=1):
        sid = f"sec-{idx:02d}"
        nav_items.append(f'<a href="#{sid}"><span class="agent">{agent}</span><span class="sub">{html.escape(subtitle)}</span></a>')
        body = md_to_html_fragment(path.read_text(encoding="utf-8"))
        sections_html.append(
            f'<section id="{sid}" class="panel">'
            f'<div class="panel-head"><span class="badge">{agent}</span><h2>{html.escape(subtitle)}</h2></div>'
            f'<div class="panel-body markdown-body">{body}</div></section>'
        )

    return NAV_TEMPLATE + "".join(nav_items) + NAV_END + MAIN_START + "".join(sections_html) + FOOTER


NAV_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>구미 아리랑 — MarqStack Growth Sprint 대시보드</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;800&family=Noto+Serif+KR:wght@600&display=swap" rel="stylesheet">
  <style>
:root {
  --bg: #0f1419;
  --surface: #1a2332;
  --surface2: #243044;
  --gold: #e8c547;
  --gold-dim: rgba(232, 197, 71, 0.15);
  --text: #e8edf5;
  --muted: #8b9cb3;
  --accent: #c45c5c;
  --line: rgba(232, 197, 71, 0.25);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Noto Sans KR", system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
  min-height: 100vh;
}
.layout {
  display: grid;
  grid-template-columns: 280px 1fr;
  min-height: 100vh;
}
@media (max-width: 960px) {
  .layout { grid-template-columns: 1fr; }
  nav.sidebar { position: relative; height: auto; }
}
nav.sidebar {
  position: sticky;
  top: 0;
  align-self: start;
  height: 100vh;
  overflow-y: auto;
  padding: 1.25rem;
  background: linear-gradient(180deg, #121a26 0%, #0d1218 100%);
  border-right: 1px solid var(--line);
}
nav.sidebar h1 {
  font-family: "Noto Serif KR", serif;
  font-size: 1.15rem;
  margin: 0 0 0.5rem;
  color: var(--gold);
  line-height: 1.35;
}
nav.sidebar .meta {
  font-size: 0.75rem;
  color: var(--muted);
  margin-bottom: 1.25rem;
  line-height: 1.5;
}
nav.sidebar a {
  display: block;
  padding: 0.55rem 0.65rem;
  margin-bottom: 0.35rem;
  border-radius: 8px;
  color: var(--text);
  text-decoration: none;
  border: 1px solid transparent;
  transition: background .15s, border-color .15s;
}
nav.sidebar a:hover {
  background: var(--gold-dim);
  border-color: var(--line);
}
nav.sidebar a .agent {
  display: block;
  font-weight: 700;
  font-size: 0.82rem;
  color: var(--gold);
}
nav.sidebar a .sub {
  font-size: 0.72rem;
  color: var(--muted);
}
.hero {
  padding: 2.5rem 2rem 1.5rem;
  background: radial-gradient(ellipse 80% 60% at 50% -20%, rgba(232, 197, 71, 0.12), transparent),
    linear-gradient(135deg, #1a2332, #0f1419);
  border-bottom: 1px solid var(--line);
}
.hero h1 {
  font-family: "Noto Serif KR", serif;
  font-size: clamp(1.75rem, 4vw, 2.35rem);
  margin: 0 0 0.75rem;
  color: var(--text);
}
.hero .tagline {
  font-size: 1.05rem;
  color: var(--muted);
  max-width: 42rem;
}
.kpi-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 0.75rem;
  margin-top: 1.5rem;
}
.kpi {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 1rem;
  text-align: center;
}
.kpi .num {
  font-weight: 800;
  font-size: 1.35rem;
  color: var(--gold);
}
.kpi .lbl {
  font-size: 0.72rem;
  color: var(--muted);
  margin-top: 0.35rem;
}
.timeline {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}
.timeline span {
  background: var(--surface2);
  padding: 0.35rem 0.65rem;
  border-radius: 999px;
  font-size: 0.75rem;
  color: var(--muted);
}
main { padding-bottom: 4rem; }
section.panel {
  margin: 1.5rem 2rem;
  background: var(--surface);
  border-radius: 16px;
  border: 1px solid var(--line);
  overflow: hidden;
}
.panel-head {
  padding: 1rem 1.25rem;
  background: linear-gradient(90deg, var(--gold-dim), transparent);
  border-bottom: 1px solid var(--line);
  display: flex;
  align-items: center;
  gap: 0.75rem;
}
.panel-head h2 {
  margin: 0;
  font-size: 1.1rem;
  font-weight: 700;
}
.badge {
  font-size: 0.7rem;
  font-weight: 800;
  letter-spacing: 0.04em;
  padding: 0.35rem 0.6rem;
  border-radius: 6px;
  background: var(--accent);
  color: #fff;
}
.panel-body {
  padding: 1.25rem 1.5rem 1.5rem;
}
.markdown-body h1 { font-size: 1.15rem; margin: 0 0 1rem; color: var(--gold); }
.markdown-body h2 { font-size: 1.05rem; margin: 1.25rem 0 0.75rem; color: var(--text); border-bottom: 1px solid var(--line); padding-bottom: 0.35rem; }
.markdown-body h3 { font-size: 0.95rem; margin: 1rem 0 0.5rem; color: #c8d4e6; }
.markdown-body p { margin: 0.65rem 0; font-size: 0.92rem; color: #c5d0e0; }
.markdown-body ul { margin: 0.5rem 0; padding-left: 1.25rem; }
.markdown-body li { margin: 0.35rem 0; font-size: 0.92rem; }
.markdown-body hr { border: none; border-top: 1px solid var(--line); margin: 1.25rem 0; }
.table-wrap { overflow-x: auto; margin: 1rem 0; }
.markdown-body table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.82rem;
}
.markdown-body th, .markdown-body td {
  border: 1px solid var(--line);
  padding: 0.5rem 0.65rem;
  text-align: left;
}
.markdown-body th {
  background: var(--surface2);
  color: var(--gold);
}
.markdown-body td { color: #b8c5d8; }
footer {
  text-align: center;
  padding: 2rem;
  font-size: 0.75rem;
  color: var(--muted);
}
  </style>
</head>
<body>
<div class="layout">
<nav class="sidebar">
  <h1>구미 아리랑<br>MarqStack</h1>
  <div class="meta">11 에이전트 Growth Sprint 산출물<br>스크롤 또는 목차로 이동</div>
"""

NAV_END = """
</nav>
<div>
<header class="hero">
  <h1>금오산 바람에 실린, 구미 사람의 아리랑</h1>
  <p class="tagline">지역 무형문화 IP를 관광·디지털·상품으로 확장하기 위한 MarqStack 통합 전략입니다. 좌측 목차에서 에이전트별 상세를 확인하세요.</p>
  <div class="kpi-row">
    <div class="kpi"><div class="num">11</div><div class="lbl">에이전트 스쿼드</div></div>
    <div class="kpi"><div class="num">+30%</div><div class="lbl">인지 목표 (검색·태그)</div></div>
    <div class="kpi"><div class="num">500</div><div class="lbl">UGC 건수 목표</div></div>
    <div class="kpi"><div class="num">NPS +25</div><div class="lbl">만족 지표</div></div>
  </div>
  <div class="timeline">
    <span>Q1 진단·콘텐츠</span>
    <span>Q2 키트·라이브</span>
    <span>Q3 축제 연계</span>
    <span>Q4 리포트·멤버십</span>
  </div>
</header>
<main>
"""

MAIN_START = ""

FOOTER = """
</main>
<footer>
  구미 아리랑 MarqStack · 산출 MD는 동일 폴더 내 · <code>python3 build_dashboard.py</code>로 HTML 재생성
</footer>
</div>
</div>
</body>
</html>
"""


if __name__ == "__main__":
    html_out = build()
    OUT.write_text(html_out, encoding="utf-8")
    print(f"Wrote {OUT}")
