"""MathTech Signature Bento-Sketchnote HTML -> PDF generator (v3).

Key improvements in v3:
- 12-column asymmetric Bento Grid (cols: 4, 5, 6, 7, 8, 12) so every chapter has a
  distinct, dynamic editorial layout instead of monotonous 2x4 symmetry.
- Content-tight, dense typography (9pt-10.2pt body, 10.5pt formulas, rich examples,
  step flows, trap-vs-right boxes, sticky tips, internal 2-col splits for wide cards)
  eliminating empty dead space inside boxes.
- 100% official MathTech brand identity (design_tokens.json).
"""

from __future__ import annotations

import base64
import html
import subprocess
from pathlib import Path
from typing import Any

from svg_lib import SVGS

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = REPO_ROOT / "assets"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

THEMES: dict[str, dict[str, str]] = {
    "brand":   {"main": "#C0392B", "bg": "#FFF8F7", "head_bg": "#FDEAE8", "border": "#E6AFA9", "pill_bg": "#FCDFD9", "pill_fg": "#8E1F15"},
    "teal":    {"main": "#0E8A7B", "bg": "#F4FCFB", "head_bg": "#DEF5F2", "border": "#96D6CE", "pill_bg": "#D5F0EC", "pill_fg": "#08574E"},
    "purple":  {"main": "#6C5CE7", "bg": "#F8F7FF", "head_bg": "#EAE6FD", "border": "#B8AEF4", "pill_bg": "#E2DCFC", "pill_fg": "#3F2FA3"},
    "amber":   {"main": "#D97706", "bg": "#FFFDF4", "head_bg": "#FEF1CE", "border": "#EEC46E", "pill_bg": "#FDE7B5", "pill_fg": "#854502"},
    "emerald": {"main": "#1E8E5A", "bg": "#F4FCF7", "head_bg": "#DCF4E7", "border": "#94D4B3", "pill_bg": "#D2EFE0", "pill_fg": "#0E5734"},
    "blue":    {"main": "#2563EB", "bg": "#F5F9FF", "head_bg": "#E0EBFE", "border": "#9EBDF9", "pill_bg": "#D8E5FD", "pill_fg": "#163FA3"},
    "trap":    {"main": "#E11D48", "bg": "#FFF5F7", "head_bg": "#FFE1E8", "border": "#F29BB0", "pill_bg": "#FDD4DF", "pill_fg": "#981035"},
    "dark":    {"main": "#1B1B2A", "bg": "#F5F6FA", "head_bg": "#1B1B2A", "border": "#94A3B8", "pill_bg": "#E2E8F0", "pill_fg": "#1B1B2A"},
}

DEFAULT_THEME_CYCLE = ["teal", "blue", "purple", "amber", "emerald", "brand", "teal", "trap", "purple", "trap"]


def _img_data_uri(filename: str) -> str:
    p = ASSETS_DIR / filename
    if not p.exists():
        return ""
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


CSS = r"""
@page {
  size: A4 portrait;
  margin: 0;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

body {
  background: #E5E7EB;
  font-family: 'Be Vietnam Pro', 'Mali', sans-serif;
  color: #1B1B2A;
  line-height: 1.32;
}

.page {
  width: 210mm;
  height: 297mm;
  background-color: #FFFFFF;
  background-image:
    radial-gradient(rgba(27, 27, 42, 0.055) 0.75px, transparent 0.75px);
  background-size: 5mm 5mm;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
  display: flex;
  flex-direction: column;
  padding: 4.2mm 5.6mm 3.8mm 5.6mm;
}

.page:last-child {
  page-break-after: auto;
  break-after: auto;
}

.mt-frame {
  position: absolute;
  inset: 2.4mm;
  border: 0.9px solid #E1E4EA;
  pointer-events: none;
  z-index: 1;
}

.mt-corner {
  position: absolute;
  width: 8.5mm;
  height: 8.5mm;
  border-color: #C0392B;
  border-style: solid;
  pointer-events: none;
  z-index: 2;
}
.mt-corner.tl { top: 2.2mm; left: 2.2mm; border-width: 2.2px 0 0 2.2px; }
.mt-corner.tr { top: 2.2mm; right: 2.2mm; border-width: 2.2px 2.2px 0 0; }
.mt-corner.bl { bottom: 2.2mm; left: 2.2mm; border-width: 0 0 2.2px 2.2px; }
.mt-corner.br { bottom: 2.2mm; right: 2.2mm; border-width: 0 2.2px 2.2px 0; }

.mt-watermark {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 150mm;
  transform: translate(-50%, -50%) rotate(-32deg);
  opacity: 0.038;
  pointer-events: none;
  z-index: 0;
}

.page > header, .page > main, .page > footer, .page > .cover-block {
  position: relative;
  z-index: 3;
}

/* ==================== SIGNATURE MATHTECH HEADER ==================== */
.mt-top-banner {
  width: 100%;
  height: 8.4mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1.6mm;
}

.mt-top-logo {
  height: 6.8mm;
  width: auto;
  display: block;
}

.mt-top-slashes {
  display: flex;
  align-items: stretch;
  height: 7.6mm;
}

.mt-slash-dark {
  width: 15mm;
  background: #1B1B2A;
  clip-path: polygon(0 0, 68% 0, 100% 100%, 32% 100%);
  margin-right: -6.5mm;
}

.mt-slash-red {
  background: linear-gradient(90deg, #C10005 0%, #A91519 100%);
  clip-path: polygon(7.5mm 0, 100% 0, 100% 100%, 0 100%);
  padding: 0 4.2mm 0 10.5mm;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  min-width: 56mm;
}

.mt-chapter-ribbon {
  color: #FFFFFF;
  font-size: 8.5pt;
  font-weight: 800;
  letter-spacing: 0.45px;
  white-space: nowrap;
}

.sk-title-strip {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: linear-gradient(100deg, #1B1B2A 0%, #2B2440 48%, #C0392B 48.3%, #A92219 100%);
  color: #FFFFFF;
  border-radius: 7px;
  padding: 1.8mm 3.8mm;
  margin-bottom: 2.2mm;
  box-shadow: 0 2px 0 rgba(27, 27, 42, 0.16);
}

.sk-title-left {
  display: flex;
  align-items: center;
  gap: 7px;
}

.sk-title-kicker {
  background: #F39C12;
  color: #1B1B2A;
  font-size: 7.2pt;
  font-weight: 800;
  padding: 1.5px 6px;
  border-radius: 4px;
  text-transform: uppercase;
}

.sk-title-main {
  font-size: 11.6pt;
  font-weight: 800;
  letter-spacing: 0.3px;
  text-transform: uppercase;
}

.sk-title-sub {
  font-family: 'Mali', 'Be Vietnam Pro', sans-serif;
  font-size: 10.4pt;
  font-weight: 700;
  color: #FFFDF7;
  text-align: right;
}

/* ==================== 12-COLUMN ASYMMETRIC BENTO GRID ==================== */
.bento-rows {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 2mm;
  min-height: 0;
}

.bento-row {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: 2mm;
  min-height: 0;
}

.bento-row.w-1 { flex: 1; }
.bento-row.w-12 { flex: 1.15; }
.bento-row.w-13 { flex: 1.3; }
.bento-row.w-15 { flex: 1.5; }
.bento-row.w-18 { flex: 1.8; }
.bento-row.w-08 { flex: 0.85; }
.bento-row.w-09 { flex: 0.92; }

.col-4  { grid-column: span 4; }
.col-5  { grid-column: span 5; }
.col-6  { grid-column: span 6; }
.col-7  { grid-column: span 7; }
.col-8  { grid-column: span 8; }
.col-12 { grid-column: span 12; }

.card {
  background: var(--card-bg, #FFFFFF);
  border: 1.5px solid var(--card-border, #D1D5DB);
  border-left: 4px solid var(--card-main, #C0392B);
  border-radius: 8.5px;
  box-shadow: 1.5px 2px 0 rgba(27, 27, 42, 0.08);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-height: 0;
}

.card.spotlight {
  border-left: 1.5px solid var(--card-main, #C0392B);
  border-top: 4px solid var(--card-main, #C0392B);
}

.card.theme-dark .card-head {
  color: #FFFFFF;
}
.card.theme-dark .card-title {
  color: #FFFFFF;
}
.card.theme-dark .num-badge {
  background: #F39C12;
  color: #1B1B2A;
}

.card-head {
  background: var(--head-bg, #F4F6F8);
  border-bottom: 1px dashed var(--card-border, #D1D5DB);
  padding: 1.4mm 2.6mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
}

.card-head-left {
  display: flex;
  align-items: center;
  gap: 6px;
  min-width: 0;
}

.num-badge {
  width: 20px;
  height: 20px;
  min-width: 20px;
  border-radius: 6px;
  background: var(--card-main, #C0392B);
  color: #FFFFFF;
  font-size: 9pt;
  font-weight: 800;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.card-title {
  font-size: 10.2pt;
  font-weight: 800;
  color: #1B1B2A;
  line-height: 1.15;
}

.head-pill {
  background: var(--card-main, #C0392B);
  color: #FFFFFF;
  font-size: 6.8pt;
  font-weight: 800;
  padding: 1.5px 6px;
  border-radius: 999px;
  white-space: nowrap;
  flex-shrink: 0;
}

.card-content {
  flex: 1;
  padding: 1.8mm 2.6mm 1.5mm 2.6mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 1.3mm;
  min-height: 0;
}

.card-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-evenly;
  gap: 1.4mm;
  font-size: 8.8pt;
  min-height: 0;
}

/* Internal 2-column split for wide cards (zero dead space!) */
.split-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2.4mm;
  align-items: center;
}

.split-2-asym {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 2.4mm;
  align-items: center;
}

.split-col {
  display: flex;
  flex-direction: column;
  gap: 1.4mm;
  min-width: 0;
}

.card-row-media {
  display: flex;
  align-items: center;
  gap: 2.4mm;
}

.card-media {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-media-top {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2mm 0;
}

.card-media-top svg {
  transform: scale(1.22);
}

.card-main {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 1.4mm;
}

/* Formula Box */
.formula-box {
  background: #FFFFFF;
  border: 1.6px solid var(--card-main, #1B1B2A);
  border-radius: 6px;
  padding: 4px 7px;
  text-align: center;
  font-size: 10.2pt;
  font-weight: 600;
  color: #1B1B2A;
  box-shadow: 2px 2px 0 rgba(27, 27, 42, 0.08);
}

.card-row-media .formula-box {
  font-size: 9.4pt;
  padding: 3.5px 5.5px;
}

.formula-line + .formula-line {
  margin-top: 2.5px;
  padding-top: 2.5px;
  border-top: 1px dashed #CBD5E1;
}

/* Step Flow */
.steps-flow {
  display: flex;
  align-items: stretch;
  gap: 3px;
}

.step-box {
  flex: 1;
  background: #FFFFFF;
  border: 1.2px solid var(--card-border, #CBD5E1);
  border-radius: 6px;
  padding: 3px 5.5px;
  font-size: 8.1pt;
  line-height: 1.24;
}

.step-box .step-head {
  color: var(--card-main, #C0392B);
  display: block;
  font-weight: 800;
  font-size: 8pt;
  margin-bottom: 1.5px;
}

.step-arrow {
  display: flex;
  align-items: center;
  color: var(--card-main, #C0392B);
  font-weight: 800;
  font-size: 9.5pt;
}

/* Worked Example */
.example-line {
  background: #FFF9E6;
  border: 1px solid #F3D17A;
  border-left: 3.2px solid #F39C12;
  border-radius: 5px;
  padding: 3.5px 7px;
  font-family: 'Mali', 'Be Vietnam Pro', sans-serif;
  font-size: 9pt;
  line-height: 1.3;
  color: #2B2418;
}

.example-line strong {
  color: #B45309;
  font-family: 'Be Vietnam Pro', sans-serif;
}

/* Sticky Note */
.sticky-box {
  background: #FEF9C3;
  border: 1.2px dashed #D97706;
  border-radius: 6px;
  padding: 3px 7px;
  font-family: 'Mali', 'Be Vietnam Pro', sans-serif;
  font-size: 8.3pt;
  line-height: 1.25;
  color: #451A03;
  display: flex;
  align-items: center;
  gap: 6px;
}

.sticky-badge {
  background: #D97706;
  color: #FFFFFF;
  font-family: 'Be Vietnam Pro', sans-serif;
  font-size: 7.1pt;
  font-weight: 800;
  padding: 1.5px 5.5px;
  border-radius: 4px;
  white-space: nowrap;
}

/* Trap vs Right */
.trap-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 5px;
}

.trap-wrong {
  background: #FFE4E6;
  border: 1.2px solid #FB7185;
  border-radius: 6px;
  padding: 3px 6.5px;
  font-size: 8.2pt;
  line-height: 1.25;
  color: #881337;
}

.trap-right {
  background: #DCFCE7;
  border: 1.2px solid #4ADE80;
  border-radius: 6px;
  padding: 3px 6.5px;
  font-size: 8.2pt;
  line-height: 1.25;
  color: #14532D;
}

/* Bullets */
.bullets {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 1.2mm;
}

.bullets li {
  position: relative;
  padding-left: 11px;
  font-size: 9.1pt;
  line-height: 1.3;
}

.bullets li::before {
  content: "";
  position: absolute;
  left: 1.5px;
  top: 6px;
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: var(--card-main, #C0392B);
}

mark.hl {
  background: #FEF08A;
  color: #1B1B2A;
  padding: 0 2.5px;
  border-radius: 3px;
  font-weight: 700;
}

/* Compact Tables */
.mini-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 8.6pt;
  background: #FFFFFF;
  border-radius: 5px;
  overflow: hidden;
}

.mini-table th, .mini-table td {
  border: 1px solid var(--card-border, #CBD5E1);
  padding: 2.6px 5px;
  text-align: center;
}

.mini-table th {
  background: var(--card-main, #1B1B2A);
  color: #FFFFFF;
  font-weight: 700;
}

.mini-table tbody tr:nth-child(even) {
  background: #F8FAFC;
}

.mini-table td.left {
  text-align: left;
}

/* Tags */
.tags-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 4px;
  margin-top: 0.6mm;
}

.tag {
  background: var(--pill-bg, #F1F5F9);
  border: 1px solid var(--card-border, #CBD5E1);
  color: var(--pill-fg, #1B1B2A);
  font-size: 7pt;
  font-weight: 700;
  padding: 1px 6.5px;
  border-radius: 999px;
  line-height: 1.25;
}

.tag.warn { background: #FFE4EA; border-color: #F43F5E; color: #9F1239; }
.tag.gold { background: #FEF3C7; border-color: #F59E0B; color: #92400E; }

/* ==================== FOOTER ==================== */
.mt-footer {
  margin-top: 1.8mm;
  padding-top: 1.4mm;
  border-top: 1.8px solid #C10005;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 8.2mm;
}

.mt-footer-left { display: flex; align-items: center; gap: 6px; }
.mt-quote {
  font-family: 'Mali', 'Be Vietnam Pro', sans-serif;
  font-size: 8.6pt;
  font-style: italic;
  font-weight: 600;
  color: #1B1B2A;
}

.mt-footer-right { display: flex; align-items: center; gap: 7px; }
.mt-web { font-size: 7.8pt; font-weight: 700; color: #C51430; }
.page-num {
  font-size: 7.8pt;
  font-weight: 800;
  color: #FFFFFF;
  background: #1B1B2A;
  border-radius: 999px;
  padding: 1.5px 9px;
  white-space: nowrap;
}

/* ==================== COVER PAGE ==================== */
.cover-page { padding: 5.5mm 7mm 4.5mm 7mm; justify-content: space-between; }

.cover-hero {
  background: linear-gradient(125deg, #1B1B2A 0%, #2B1F3A 55%, #C0392B 100%);
  color: #FFFFFF;
  border-radius: 14px;
  padding: 5.5mm 7mm;
  margin: 2mm 0 2.8mm 0;
  box-shadow: 0 4px 0 rgba(192, 57, 43, 0.25);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 5mm;
}

.cover-hero-text { flex: 1; }
.cover-hero-kicker {
  display: inline-block;
  background: #F39C12;
  color: #1B1B2A;
  font-size: 8.5pt;
  font-weight: 800;
  padding: 2.5px 10px;
  border-radius: 999px;
  margin-bottom: 2.5mm;
}

.cover-hero h1 { font-size: 25pt; font-weight: 800; line-height: 1.12; letter-spacing: 0.5px; }
.cover-hero h2 { font-size: 14.5pt; font-weight: 700; color: #FDE68A; margin-top: 1.5mm; }
.cover-hero p { font-size: 9pt; color: #F1F5F9; margin-top: 2mm; line-height: 1.38; }

.cover-hero-badge {
  width: 34mm;
  height: 34mm;
  border-radius: 50%;
  background: #FFFFFF;
  border: 3.5px solid #F39C12;
  color: #C0392B;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  flex-shrink: 0;
}

.cover-hero-badge .big-num { font-size: 26pt; font-weight: 800; line-height: 1; }
.cover-hero-badge .small-lbl { font-size: 7.5pt; font-weight: 800; color: #1B1B2A; text-transform: uppercase; }

.toc-box {
  flex: 1;
  background: #FFFFFF;
  border: 1.5px solid #E1E4EA;
  border-top: 4px solid #C0392B;
  border-radius: 12px;
  padding: 3.8mm 4.5mm;
  display: flex;
  flex-direction: column;
  gap: 2.5mm;
  margin-bottom: 2.5mm;
}

.toc-title {
  font-size: 11pt;
  font-weight: 800;
  color: #1B1B2A;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.5px dashed #E1E4EA;
  padding-bottom: 1.8mm;
}

.toc-subtitle {
  font-size: 8.4pt;
  color: #C0392B;
}

.toc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 2.2mm 3.2mm; flex: 1; }

.toc-item {
  display: flex;
  align-items: center;
  gap: 7px;
  background: #F8FAFC;
  border: 1.2px solid #E2E8F0;
  border-left: 3.5px solid var(--toc-color, #C0392B);
  border-radius: 8px;
  padding: 2mm 2.8mm;
}

.toc-item-num {
  width: 24px;
  height: 24px;
  min-width: 24px;
  border-radius: 6px;
  background: var(--toc-color, #C0392B);
  color: #FFFFFF;
  font-size: 9pt;
  font-weight: 800;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.toc-item-text { flex: 1; min-width: 0; }
.toc-item-name { font-size: 8.8pt; font-weight: 700; color: #1B1B2A; line-height: 1.2; }
.toc-item-desc { font-size: 7.4pt; color: #475569; margin-top: 1px; }
.toc-item-pg {
  font-size: 7.6pt;
  font-weight: 800;
  color: #FFFFFF;
  background: #1B1B2A;
  border-radius: 999px;
  padding: 1.5px 7px;
  white-space: nowrap;
}

.cover-tip {
  background: #FFF9E6;
  border: 1.4px solid #F39C12;
  border-left: 4.5px solid #C0392B;
  border-radius: 9px;
  padding: 2.4mm 3.8mm;
  font-size: 8.5pt;
  color: #1B1B2A;
  display: flex;
  align-items: center;
  gap: 8px;
}

.katex { font-size: 1.03em !important; }
.formula-box .katex { font-size: 1.07em !important; }
"""


def _build_theme_css() -> str:
    rules: list[str] = []
    for name, t in THEMES.items():
        rules.append(
            f".theme-{name} {{"
            f" --card-main: {t['main']};"
            f" --card-bg: {t['bg']};"
            f" --head-bg: {t['head_bg']};"
            f" --card-border: {t['border']};"
            f" --pill-bg: {t['pill_bg']};"
            f" --pill-fg: {t['pill_fg']};"
            f" --toc-color: {t['main']};"
            f" }}"
        )
    return "\n".join(rules)


def _render_blocks(spec: dict[str, Any]) -> str:
    """Render inner content blocks (formula, steps, trap_pair, table, example, bullets, sticky)."""
    inner: list[str] = []

    formula = spec.get("formula")
    if formula:
        if isinstance(formula, list):
            lines = "".join(f'<div class="formula-line">{f}</div>' for f in formula)
            inner.append(f'<div class="formula-box">{lines}</div>')
        else:
            inner.append(f'<div class="formula-box">{formula}</div>')

    steps = spec.get("steps")
    if steps:
        flow_parts = []
        for s_idx, (s_head, s_body) in enumerate(steps):
            if s_idx > 0:
                flow_parts.append('<div class="step-arrow">➜</div>')
            flow_parts.append(f'<div class="step-box"><span class="step-head">{s_head}</span>{s_body}</div>')
        inner.append(f'<div class="steps-flow">{"".join(flow_parts)}</div>')

    trap_pair = spec.get("trap_pair")
    if trap_pair:
        wrong, right = trap_pair
        inner.append(
            f'<div class="trap-grid">'
            f'<div class="trap-wrong"><strong>✗ Sai:</strong> {wrong}</div>'
            f'<div class="trap-right"><strong>✓ Đúng:</strong> {right}</div>'
            f'</div>'
        )

    table = spec.get("table")
    if table:
        headers = "".join(f"<th>{h}</th>" for h in table["headers"])
        rows_html = []
        for row in table["rows"]:
            tds = []
            for c_idx, cell in enumerate(row):
                cls = ' class="left"' if table.get("left_cols") and c_idx in table["left_cols"] else ""
                tds.append(f"<td{cls}>{cell}</td>")
            rows_html.append(f"<tr>{''.join(tds)}</tr>")
        inner.append(
            f'<table class="mini-table"><thead><tr>{headers}</tr></thead>'
            f'<tbody>{"".join(rows_html)}</tbody></table>'
        )

    if spec.get("example"):
        inner.append(f'<div class="example-line"><strong>Ví dụ:</strong> {spec["example"]}</div>')

    bullets = spec.get("bullets") or []
    if bullets:
        li_html = "".join(f"<li>{b}</li>" for b in bullets)
        inner.append(f'<ul class="bullets">{li_html}</ul>')

    sticky = spec.get("sticky")
    if sticky:
        s_label, s_text = sticky
        inner.append(
            f'<div class="sticky-box">'
            f'<span class="sticky-badge">{html.escape(s_label)}</span>'
            f'<span>{s_text}</span>'
            f'</div>'
        )

    return "".join(inner)


def _render_card(card: dict[str, Any], idx: int) -> str:
    theme_name = card.get("theme", DEFAULT_THEME_CYCLE[idx % len(DEFAULT_THEME_CYCLE)])
    if theme_name not in THEMES:
        theme_name = "brand"
    cols = card.get("cols", 6)

    classes = ["card", f"col-{cols}", f"theme-{theme_name}"]
    if card.get("spotlight"):
        classes.append("spotlight")

    parts: list[str] = [f'<div class="{" ".join(classes)}">']

    num = html.escape(str(card["num"]))
    title = card["title"]
    head_pill = f'<span class="head-pill">{html.escape(card["head_pill"])}</span>' if card.get("head_pill") else ""
    parts.append(
        f'<div class="card-head">'
        f'<div class="card-head-left"><span class="num-badge">{num}</span><div class="card-title">{title}</div></div>'
        f'{head_pill}'
        f'</div>'
    )

    parts.append('<div class="card-content">')
    parts.append('<div class="card-body">')

    # Wide internal 2-column split (for col-12 or col-8 cards!)
    if card.get("split_left") and card.get("split_right"):
        split_cls = "split-2-asym" if card.get("split_asym") else "split-2"
        parts.append(
            f'<div class="{split_cls}">'
            f'<div class="split-col">{_render_blocks(card["split_left"])}</div>'
            f'<div class="split-col">{_render_blocks(card["split_right"])}</div>'
            f'</div>'
        )
    else:
        svg_key = card.get("svg")
        svg_markup = SVGS.get(svg_key, "") if svg_key else ""
        content_html = _render_blocks(card)

        if svg_markup:
            pos = card.get("svg_pos", "left")
            if pos == "top":
                parts.append(f'<div class="card-media-top">{svg_markup}</div>')
                parts.append(content_html)
            elif pos == "right":
                parts.append(
                    f'<div class="card-row-media">'
                    f'<div class="card-main">{content_html}</div>'
                    f'<div class="card-media">{svg_markup}</div>'
                    f'</div>'
                )
            else:
                parts.append(
                    f'<div class="card-row-media">'
                    f'<div class="card-media">{svg_markup}</div>'
                    f'<div class="card-main">{content_html}</div>'
                    f'</div>'
                )
        else:
            parts.append(content_html)

    parts.append("</div>")

    tags = card.get("tags") or []
    if tags:
        tag_spans = []
        for t in tags:
            if isinstance(t, tuple):
                label, style = t
                tag_spans.append(f'<span class="tag {style}">{html.escape(label)}</span>')
            else:
                tag_spans.append(f'<span class="tag">{html.escape(t)}</span>')
        parts.append(f'<div class="tags-row">{"".join(tag_spans)}</div>')

    parts.append("</div></div>")
    return "\n".join(parts)


def _page_decorations(wm_uri: str) -> str:
    wm = f'<img class="mt-watermark" src="{wm_uri}" alt=""/>' if wm_uri else ""
    return (
        '<div class="mt-frame"></div>'
        '<div class="mt-corner tl"></div>'
        '<div class="mt-corner tr"></div>'
        '<div class="mt-corner bl"></div>'
        '<div class="mt-corner br"></div>'
        f"{wm}"
    )


def _render_top_banner(logo_uri: str, label: str) -> str:
    logo = f'<img class="mt-top-logo" src="{logo_uri}" alt="MathTech"/>' if logo_uri else "<strong>MATHTECH</strong>"
    return (
        f'<div class="mt-top-banner">'
        f'{logo}'
        f'<div class="mt-top-slashes">'
        f'<div class="mt-slash-dark"></div>'
        f'<div class="mt-slash-red"><span class="mt-chapter-ribbon">{html.escape(label)}</span></div>'
        f'</div>'
        f'</div>'
    )


def _render_cover(book: dict[str, Any], logo_uri: str, wm_uri: str, total_pages: int) -> str:
    toc_themes = ["teal", "blue", "purple", "amber", "brand", "emerald", "teal", "purple", "blue", "amber", "brand"]
    toc_items = []
    for idx, pg in enumerate(book["pages"], start=2):
        theme = toc_themes[(idx - 2) % len(toc_themes)]
        toc_items.append(
            f'<div class="toc-item theme-{theme}">'
            f'<span class="toc-item-num">{idx - 1}</span>'
            f'<div class="toc-item-text">'
            f'<div class="toc-item-name">{pg["subtitle"]}</div>'
            f'<div class="toc-item-desc">{pg.get("toc_desc", "")}</div>'
            f'</div>'
            f'<span class="toc-item-pg">Tr. {idx}</span>'
            f'</div>'
        )

    banner_html = _render_top_banner(logo_uri, book["badge"])
    grade_num = html.escape(str(book.get("grade_num", "9")))

    return f"""
<section class="page cover-page">
  {_page_decorations(wm_uri)}
  <header>{banner_html}</header>

  <div class="cover-block cover-hero">
    <div class="cover-hero-text">
      <div class="cover-hero-kicker">{html.escape(book["kicker"])}</div>
      <h1>{html.escape(book["title"])}</h1>
      <h2>{html.escape(book["grade_title"])}</h2>
      <p>{html.escape(book["description"])}</p>
    </div>
    <div class="cover-hero-badge">
      <span class="small-lbl">TOÁN LỚP</span>
      <span class="big-num">{grade_num}</span>
      <span class="small-lbl">GDPT 2018</span>
    </div>
  </div>

  <div class="cover-block toc-box">
    <div class="toc-title">
      <span>MỤC LỤC CHUYÊN ĐỀ ({len(book["pages"])} TRANG TỔNG HỢP)</span>
      <span class="toc-subtitle">Chuẩn nhận diện MathTech</span>
    </div>
    <div class="toc-grid">{"".join(toc_items)}</div>
  </div>

  <div class="cover-block cover-tip">
    {SVGS["lightbulb"]}
    <div>
      <strong>Cách dùng sổ tay MathTech hiệu quả:</strong> Mỗi chuyên đề gói gọn trong <strong>1 trang A4 trực quan</strong> với bố cục bento đa dạng &amp; hệ màu nhận diện MathTech (xanh ngọc = khái niệm, đỏ đô/tím = công thức cốt lõi, vàng = ví dụ &amp; mẹo nhanh, đỏ hồng = bẫy hay mất điểm).
    </div>
  </div>

  <footer class="mt-footer">
    <div class="mt-footer-left">
      {SVGS["footer_notebook"]}
      <span class="mt-quote">“Học để hiểu, hiểu để vận dụng.”</span>
    </div>
    <div class="mt-footer-right">
      <span class="mt-web">www.mathtech.vn</span>
      <span class="page-num">Trang 1 / {total_pages}</span>
      {SVGS["footer_plant"]}
    </div>
  </footer>
</section>
"""


def _render_knowledge_page(pg: dict[str, Any], page_no: int, total_pages: int, logo_uri: str, wm_uri: str) -> str:
    banner_html = _render_top_banner(logo_uri, pg["chapter_label"])
    quote = pg.get("quote", "Học để hiểu, hiểu để vận dụng.")

    # Render flexible Bento rows
    rows_html = []
    card_counter = 0
    for row in pg["bento_rows"]:
        weight = row.get("weight", "w-1")
        cards_markup = []
        for c in row["cards"]:
            cards_markup.append(_render_card(c, card_counter))
            card_counter += 1
        rows_html.append(f'<div class="bento-row {weight}">{"".join(cards_markup)}</div>')

    return f"""
<section class="page">
  {_page_decorations(wm_uri)}
  <header>
    {banner_html}
    <div class="sk-title-strip">
      <div class="sk-title-left">
        <span class="sk-title-kicker">SKETCHNOTE</span>
        <span class="sk-title-main">{html.escape(pg.get("banner_title", "TỔNG HỢP KIẾN THỨC"))}</span>
      </div>
      <div class="sk-title-sub">{pg["subtitle"]}</div>
    </div>
  </header>

  <main class="bento-rows">
    {"".join(rows_html)}
  </main>

  <footer class="mt-footer">
    <div class="mt-footer-left">
      {SVGS["footer_notebook"]}
      <span class="mt-quote">“{html.escape(quote)}”</span>
    </div>
    <div class="mt-footer-right">
      <span class="mt-web">www.mathtech.vn</span>
      <span class="page-num">Trang {page_no} / {total_pages}</span>
      {SVGS["footer_plant"]}
    </div>
  </footer>
</section>
"""


def build_html(book: dict[str, Any]) -> str:
    logo_uri = _img_data_uri("logo_mathtech_compact.png")
    wm_uri = _img_data_uri("Watermark_Opacity_20.png")
    total_pages = 1 + len(book["pages"])
    sections = [_render_cover(book, logo_uri, wm_uri, total_pages)]
    for idx, pg in enumerate(book["pages"], start=2):
        sections.append(_render_knowledge_page(pg, idx, total_pages, logo_uri, wm_uri))

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(book["title"])} — {html.escape(book["grade_title"])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,600;0,700;0,800;1,400&family=Mali:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
  <style>{CSS}
{_build_theme_css()}</style>
</head>
<body>
  {"".join(sections)}
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (typeof renderMathInElement === "function") {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{ left: "$$", right: "$$", display: true }},
            {{ left: "$", right: "$", display: false }}
          ],
          throwOnError: false
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def render_book_to_pdf(book: dict[str, Any], out_pdf: Path) -> Path:
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    out_html = out_pdf.with_suffix(".html")
    out_html.write_text(build_html(book), encoding="utf-8")

    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=8000",
        f"--print-to-pdf={out_pdf}",
        out_html.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not out_pdf.exists():
        raise RuntimeError(f"Chrome PDF export failed (code {res.returncode}): {res.stderr}")
    return out_pdf
