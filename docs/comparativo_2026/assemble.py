#!/usr/bin/env python3
"""Assemble translated HTML part-fragments into ONE self-contained report page.
Run as: python "C:/Users/muzph/projetos/designcourt/docs/comparativo_2026/assemble.py"
"""
from __future__ import annotations

import html
import re
import unicodedata
from pathlib import Path

# ---------------------------------------------------------------- CONFIG
BASE = Path(__file__).resolve().parent
PARTS = [
    ("pt_part1.frag.html", "Parte 1: DesignCourt (Contrato, Juiz e VLM)"),
    ("pt_part2.frag.html", "Parte 2: Impeccable vs HeroUI Pro"),
    ("pt_part3.frag.html", "Parte 3: Ecossistema 2026 & Veredito"),
]
OUT = BASE / "relatorio_comparativo_designcourt_2026.html"
LANG = "pt-BR"
TITLE = "DesignCourt vs Impeccable vs HeroUI Pro & O Ecossistema de Design AI em 2026"
SUBTITLE = "Auditoria técnica aprofundada, benchmarks empíricos reproduzíveis, análise dos 78 princípios de Design Taste e a arquitetura do compilador de design moderno (Contrato, Juiz Determinístico e VLM Taste Loop)."
KICKER = "Pesquisa e Engenharia de Sistemas de Design"
META: list[tuple[str, str]] = [
    ("Data", "Setembro de 2026"),
    ("Versão DesignCourt", "v0.1.0 -> v0.2.0"),
    ("Corpus de Benchmark", "48 páginas rotuladas + Bateria 2 Incident"),
    ("Taxa de Escape de Blockers", "DesignCourt: 6.7% | Impeccable: 40.0% | Baseline: 100.0%"),
    ("Velocidade de Execução", "DesignCourt: 1.5s | Impeccable: 57.0s"),
]
# ------------------------------------------------------------------------

HEADING_RE = re.compile(r"<(h[23])(\s[^>]*)?>(.*?)</\1>", re.S | re.I)
TAG_RE = re.compile(r"<[^>]+>")


def slug(text: str, used: set[str]) -> str:
    plain = html.unescape(TAG_RE.sub("", text))
    plain = unicodedata.normalize("NFKD", plain).encode("ascii", "ignore").decode()
    plain = re.sub(r"[^a-zA-Z0-9]+", "-", plain).strip("-").lower() or "secao"
    base, n = plain, 2
    while plain in used:
        plain = f"{base}-{n}"
        n += 1
    used.add(plain)
    return plain


def add_ids(fragment: str, used: set[str], toc: list[str]) -> str:
    def repl(m: re.Match[str]) -> str:
        tag, attrs, inner = m.group(1).lower(), m.group(2) or "", m.group(3)
        sid, level = slug(inner, used), int(m.group(1)[1])
        label = html.escape(html.unescape(TAG_RE.sub("", inner)).strip())
        toc.append(f'<li class="lvl{level}"><a href="#{sid}">{label}</a></li>')
        return f'<{tag} id="{sid}"{attrs}>{inner}</{tag}>'

    return HEADING_RE.sub(repl, fragment)


CSS = """
:root{--bg:#0d1117;--bg2:#131a24;--fg:#e6edf3;--muted:#9aa7b4;--line:#26303d;
 --accent:#5ac8fa;--accent2:#f7b955;--mono:ui-monospace,Consolas,monospace;--card-bg:#121926}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);
 font:15px/1.65 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{display:grid;grid-template-columns:320px minmax(0,1fr);max-width:1600px;margin:0 auto}
aside{position:sticky;top:0;align-self:start;height:100vh;overflow-y:auto;
 border-right:1px solid var(--line);background:var(--bg2);padding:26px 18px 60px}
aside h2{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin:0 0 12px}
nav ol{list-style:none;margin:0;padding:0}
nav a{display:block;color:var(--muted);text-decoration:none;font-size:.84rem;
 padding:4px 8px;border-radius:6px;border-left:2px solid transparent}
nav a:hover{color:var(--fg);background:#1d2634}
nav li.lvl2>a{color:var(--fg);font-weight:600;margin-top:10px}
nav li.lvl3>a{padding-left:18px;font-size:.78rem;color:#8595a6}
main{padding:44px 48px 120px;min-width:0}
.cover{border:1px solid var(--line);border-radius:16px;padding:34px;margin-bottom:40px;
 background:linear-gradient(160deg,#161d29,#101722)}
.cover .kicker{color:var(--accent);font-size:.76rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700}
.cover h1{margin:.4em 0 .2em;font-size:2.05rem;line-height:1.25;color:#ffffff}
.cover p{color:var(--muted);margin:.5em 0 0;max-width:85ch;font-size:1.02rem}
.meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:24px}
.meta div{border:1px solid var(--line);border-radius:8px;padding:10px 14px;background:#121926}
.meta b{display:block;color:var(--muted);font-size:.7rem;letter-spacing:.08em;text-transform:uppercase;margin-bottom:2px}
section h2{font-size:1.6rem;margin:3.2rem 0 1rem;padding-bottom:.45rem;border-bottom:1px solid var(--line);scroll-margin-top:24px;color:#fff}
section h3{font-size:1.2rem;margin:2rem 0 .6rem;color:var(--accent);scroll-margin-top:24px}
section h4{font-size:1rem;margin:1.4rem 0 .4rem;color:var(--accent2)}
p,li{color:#c9d1d9}
ul,ol{padding-left:1.4rem} li{margin:.3em 0}
code{font-family:var(--mono);font-size:.86em;background:#1e2733;border:1px solid var(--line);
 border-radius:5px;padding:.1em .38em;color:#9ee7ff}
pre{background:#0b0f16;border:1px solid var(--line);border-radius:10px;padding:16px 18px;
 overflow-x:auto;font-size:.83rem;line-height:1.55}
pre code{background:none;border:0;padding:0;color:#d8e6f2}
table{width:100%;border-collapse:collapse;margin:1.4rem 0;font-size:.86rem;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
th{background:#1b2431;color:#fff;font-weight:600}
tbody tr:nth-child(even){background:#121926}
tbody tr:hover{background:#182232}
blockquote{margin:1.2rem 0;padding:.7rem 1.1rem;border-left:3px solid var(--accent);
 background:#131c28;border-radius:0 8px 8px 0;color:#cbd5e1}
hr{border:0;border-top:1px solid var(--line);margin:3rem 0}
footer{color:var(--muted);font-size:.82rem;border-top:1px solid var(--line);margin-top:70px;padding-top:20px}
@media (max-width:1000px){.wrap{grid-template-columns:1fr}
 aside{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line)}
 main{padding:26px 18px 80px}}
"""


def build() -> tuple[Path, int, int, int]:
    used: set[str] = set()
    toc: list[str] = []
    sections: list[str] = []
    for fname, label in PARTS:
        path = BASE / fname
        if not path.exists():
            raise SystemExit(f"fragmento ausente: {path}")
        frag = path.read_text(encoding="utf-8").strip()
        frag = re.sub(r"<h1[^>]*>.*?</h1>", "", frag, flags=re.S | re.I)
        sections.append(
            f'<section class="part" aria-label="{html.escape(label)}">\n'
            f"{add_ids(frag, used, toc)}\n</section>"
        )

    meta = "\n".join(f"<div><b>{html.escape(k)}</b>{html.escape(v)}</div>" for k, v in META)
    doc = f"""<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE)}</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<aside><h2>Sumário</h2><nav><ol>
{chr(10).join(toc)}
</ol></nav></aside>
<main>
<header class="cover">
  <div class="kicker">{html.escape(KICKER)}</div>
  <h1>{html.escape(TITLE)}</h1>
  <p>{SUBTITLE}</p>
  <div class="meta">{meta}</div>
</header>
{chr(10).join(sections)}
<footer>
  DesignCourt 2026 · Relatório Técnico Comparativo · Gerado via Orquestração de Subagents
</footer>
</main>
</div>
</body>
</html>
"""
    OUT.write_text(doc, encoding="utf-8")
    lines, size = len(doc.splitlines()), len(doc.encode("utf-8"))
    return OUT, lines, size, len(toc)


if __name__ == "__main__":
    path, lines, size, toc_count = build()
    print(f"ok: {path} | {lines} linhas | {size} bytes | {toc_count} itens de sumario")
