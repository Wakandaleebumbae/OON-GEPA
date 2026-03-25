#!/usr/bin/env python3
"""MarqStack 리브랜딩: 그리스 신화 → 스타트업 네이밍 일괄 치환."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

AGENT_RENAMES = [
    ("mnemosyne-orchestrator.md", "nexus-orchestrator.md"),
    ("euterpe-ai-orchestrator.md", "sync-ops-orchestrator.md"),
    ("hephaestus-product-developer.md", "build-forge-developer.md"),
    ("clio-brand-diagnostician.md", "market-pulse-diagnostician.md"),
    ("calliope-concept-planner.md", "story-lab-planner.md"),
    ("erato-promotion-manager.md", "growth-spark-manager.md"),
    ("polyhymnia-pricing-strategist.md", "price-quant-strategist.md"),
    ("melpomene-livecommerce-specialist.md", "live-cast-specialist.md"),
    ("thalia-customer-simulator.md", "persona-lab-simulator.md"),
    ("terpsichore-experience-manager.md", "journey-map-manager.md"),
    ("urania-memory-designer.md", "recall-ai-designer.md"),
]

CONTENT_REPLACEMENTS = [
    ("mnemosyne-orchestrator", "nexus-orchestrator"),
    ("euterpe-ai-orchestrator", "sync-ops-orchestrator"),
    ("hephaestus-product-developer", "build-forge-developer"),
    ("clio-brand-diagnostician", "market-pulse-diagnostician"),
    ("calliope-concept-planner", "story-lab-planner"),
    ("erato-promotion-manager", "growth-spark-manager"),
    ("polyhymnia-pricing-strategist", "price-quant-strategist"),
    ("melpomene-livecommerce-specialist", "live-cast-specialist"),
    ("thalia-customer-simulator", "persona-lab-simulator"),
    ("terpsichore-experience-manager", "journey-map-manager"),
    ("urania-memory-designer", "recall-ai-designer"),
    ("므네모시네 프로젝트", "MarqStack"),
    ("에우테르페의", "SyncOps의"),
    ("헤파이스토스의", "BuildForge의"),
    ("칼리오페의", "StoryLab의"),
    ("폴리힘니아의", "PriceQuant의"),
    ("멜포메네의", "LiveCast의"),
    ("테르프시코레의", "JourneyMap의"),
    ("유라니아의", "RecallAI의"),
    ("클리오의", "MarketPulse의"),
    ("에라토의", "GrowthSpark의"),
    ("탈리아의", "PersonaLab의"),
    ("므네모시네의", "Nexus의"),
    # Title lines with (English)
    ("# 므네모시네 전략 총괄자 (Mnemosyne Strategic Director)", "# Nexus — Chief Strategist"),
    ("# 에우테르페(Euterpe)", "# SyncOps"),
    ("# 헤파이스토스(Hephaestus)", "# BuildForge"),
    ("# 칼리오페(Calliope)", "# StoryLab"),
    ("# 에라토(Erato)", "# GrowthSpark"),
    ("# 폴리힘니아(Polyhymnia)", "# PriceQuant"),
    ("# 멜포메네(Melpomene)", "# LiveCast"),
    ("# 탈리아(Thalia)", "# PersonaLab"),
    ("# 테르프시코레(Terpsichore)", "# JourneyMap"),
    ("# 유라니아(Urania)", "# RecallAI"),
    ("# 클리오(Clio)", "# MarketPulse"),
    ("에우테르페", "SyncOps"),
    ("헤파이스토스", "BuildForge"),
    ("칼리오페", "StoryLab"),
    ("폴리힘니아", "PriceQuant"),
    ("멜포메네", "LiveCast"),
    ("테르프시코레", "JourneyMap"),
    ("유라니아", "RecallAI"),
    ("클리오", "MarketPulse"),
    ("에라토", "GrowthSpark"),
    ("탈리아", "PersonaLab"),
    ("므네모시네", "Nexus"),
    ("Mnemosyne Strategic Director", "Nexus Chief Strategist"),
    ("Mnemosyne", "Nexus"),
    ("Euterpe", "SyncOps"),
    ("Hephaestus", "BuildForge"),
    ("Calliope", "StoryLab"),
    ("Polyhymnia", "PriceQuant"),
    ("Melpomene", "LiveCast"),
    ("Terpsichore", "JourneyMap"),
    ("Urania", "RecallAI"),
    ("Clio", "MarketPulse"),
    ("Erato", "GrowthSpark"),
    ("Thalia", "PersonaLab"),
    ("9개 뮤즈 에이전트", "8 Specialists + SyncOps"),
    ("9개 뮤즈", "8 Specialists"),
    ("8개 뮤즈", "8 Specialists"),
    ("8개 전문 뮤즈", "8 Specialists"),
    ("9명의 뮤즈", "8 Specialists"),
    ("8명의 뮤즈", "8 Specialists"),
    ("8명의 자매 뮤즈", "8 Specialists"),
    ("뮤즈 간", "Squad 간"),
    ("뮤즈들의", "Squad의"),
    ("뮤즈들이", "Squad이"),
    ("뮤즈들과", "Squad과"),
    ("뮤즈들을", "Squad을"),
    ("뮤즈들에게", "Squad에게"),
    ("뮤즈들", "Squad"),
    ("뮤즈와", "Squad와"),
    ("뮤즈를", "Squad를"),
    ("뮤즈가", "Squad가"),
    ("뮤즈의", "Squad의"),
    ("뮤즈 ", "Specialist "),
    (" 뮤즈", " Specialist"),
    (
        "그리스 신화의 기억의 여신 므네모시네와 9명의 뮤즈 딸들, 그리고 대장장이의 신 헤파이스토스를 모델로 하여,",
        "MarqStack Squad(11 AI Specialists)을 기반으로,",
    ),
    ("그리스 신화의 ", ""),
    ("기억의 여신 ", ""),
    ("대장장이의 신 ", ""),
    ("역사의 뮤즈 → ", "Market Intel → "),
    ("서사시의 뮤즈 → ", "Narrative → "),
    ("서정시의 뮤즈 → ", "Growth → "),
    ("성가의 뮤즈 → ", "Revenue → "),
    ("비극의 뮤즈 → ", "Live → "),
    ("희극의 뮤즈 → ", "Simulation → "),
    ("춤의 뮤즈 → ", "CX → "),
    ("천문학의 뮤즈 → ", "Memory → "),
    ("음악의 뮤즈 → ", "Ops → "),
    ("역사의 뮤즈로서", "Market Intel 리드로서"),
    ("서사시의 뮤즈로서", "Narrative 리드로서"),
    ("서정시의 뮤즈로서", "Growth 리드로서"),
    ("성가의 뮤즈로서", "Revenue 리드로서"),
    ("비극의 뮤즈로서", "Live 리드로서"),
    ("희극의 뮤즈로서", "Simulation 리드로서"),
    ("춤의 뮤즈로서", "CX 리드로서"),
    ("천문학의 뮤즈로서", "Memory 리드로서"),
    ("음악의 뮤즈이자", "Ops 리드이자"),
    ("음악의 뮤즈로서", "Ops 리드로서"),
    ("마케팅 심포니", "Growth Sprint"),
    ("교향곡", "스프린트"),
    ("mnemosyne_integrated_strategy", "marqstack_integrated_strategy"),
    ("mnemosyne_integrated_strategic_masterplan", "marqstack_integrated_strategic_masterplan"),
    ("Mnemosyne_Project", "MarqStack_Project"),
    ("muse_collaboration", "squad_collaboration"),
    ("Muse ", "Squad "),
    # Deliverable filename prefixes in 문서
    ("calliope_", "storylab_"),
    ("clio_", "marketpulse_"),
    ("erato_", "growthspark_"),
    ("euterpe_", "syncops_"),
    ("hephaestus_", "buildforge_"),
    ("melpomene_", "livecast_"),
    ("polyhymnia_", "pricequant_"),
    ("terpsichore_", "journeymap_"),
    ("thalia_", "personalab_"),
    ("urania_", "recallai_"),
    ("mnemosyne_", "marqstack_"),
]

FILE_NAME_REPLACEMENTS = [
    ("calliope_", "storylab_"),
    ("clio_", "marketpulse_"),
    ("erato_", "growthspark_"),
    ("euterpe_", "syncops_"),
    ("hephaestus_", "buildforge_"),
    ("melpomene_", "livecast_"),
    ("polyhymnia_", "pricequant_"),
    ("terpsichore_", "journeymap_"),
    ("thalia_", "personalab_"),
    ("urania_", "recallai_"),
    ("mnemosyne_", "marqstack_"),
]


def transform_text(s: str) -> str:
    for old, new in CONTENT_REPLACEMENTS:
        s = s.replace(old, new)
    s = re.sub(r"Specialist Specialist", "Specialist", s)
    return s


def fix_yaml_name(text: str, new_slug: str) -> str:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("name: "):
            lines[i] = f"name: {new_slug}"
            break
    out = "\n".join(lines)
    if text.endswith("\n"):
        out += "\n"
    return out


def rename_agent_files():
    agents = ROOT / ".claude" / "agents"
    for old_fn, new_fn in AGENT_RENAMES:
        op = agents / old_fn
        if not op.exists():
            continue
        text = op.read_text(encoding="utf-8")
        text = transform_text(text)
        new_slug = new_fn.replace(".md", "")
        text = fix_yaml_name(text, new_slug)
        np = agents / new_fn
        np.write_text(text, encoding="utf-8")
        op.unlink()
        print("agent:", old_fn, "->", new_fn)


def process_all_md():
    for p in ROOT.rglob("*.md"):
        if "scripts/rebrand_marqstack" in str(p):
            continue
        rel = str(p.relative_to(ROOT))
        if rel.startswith(".claude/agents/"):
            continue  # already done
        try:
            text = p.read_text(encoding="utf-8")
        except Exception:
            continue
        new_text = transform_text(text)
        if new_text != text:
            p.write_text(new_text, encoding="utf-8")
            print("updated:", rel)


def rename_deliverable_files():
    # Multi-pass: sort by key length desc so longer patterns win
    pairs = sorted(FILE_NAME_REPLACEMENTS, key=lambda x: len(x[0]), reverse=True)
    for p in list(ROOT.rglob("*.md")):
        name = p.name
        new_name = name
        for old, new in pairs:
            new_name = new_name.replace(old, new)
        if new_name != name:
            np = p.with_name(new_name)
            if np.exists() and np != p:
                print("skip exists:", new_name)
                continue
            p.rename(np)
            print("rename:", name, "->", new_name)


def main():
    rename_agent_files()
    process_all_md()
    rename_deliverable_files()
    print("Done.")


if __name__ == "__main__":
    main()
