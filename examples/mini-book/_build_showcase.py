# -*- coding: utf-8 -*-
"""One-shot builder for examples/mini-book/showcase.html (run from repo anytime)."""
from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "skills" / "sansheng-distill" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from verify_page import lint_html  # noqa: E402

TOKENS = (
    ":root{--ink:#171411;--red:#c0392b;--gold:#b8860b;--bg:#f7f3ea}"
    "body{background:var(--bg);color:var(--ink);font-family:system-ui,sans-serif;margin:0;padding:1rem}"
    'body[data-theme="dark"]{--ink:#eee;--bg:#1a1814}'
    ".panel{display:none}.panel.on{display:block}.tab{margin-right:.5rem}"
    ".src-note{opacity:.7;font-size:.85rem}.bd-chapter{display:none}.bd-chapter.open{display:block}"
)
TABS = [
    ("panel-glance", "全书速览"),
    ("panel-full", "逐章精读"),
    ("panel-judge", "批判与评价"),
    ("panel-action", "行动清单"),
    ("panel-extend", "延伸阅读"),
]
COVER = (
    '<img class="cb-cover" alt="The Tiny Compass cover" '
    "src=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='320'%3E"
    "%3Crect width='100%25' height='100%25' fill='%23c0392b'/%3E"
    "%3Ctext x='50%25' y='50%25' fill='white' font-size='18' text-anchor='middle'%3ETiny Compass%3C/text%3E"
    '%3C/svg%3E">'
)
NAPKIN_ONE_LINER = "先写清目的地,再打开任何新工具,否则优化只会放大最初的错"
FORMULA_READ = (
    "为什么先地图:假速度乘上错误方向,距离目标越远;"
    "真诊断先付一点时间,后面少付一年利息。"
)
GOOD_TITLE_1 = "假速度比停下来更贵所以地图必须先于捷径"
GOOD_TITLE_2 = "行动要写成可回放实验而不是靠意志硬刚"
GOOD_CH = (
    f'<section class="bd-chapter" id="ch-1" data-source="第1章"><h3>{GOOD_TITLE_1}</h3>'
    "<p>坡道开场:旅行者总想抄近路,却把地图当成可选项。"
    "地图不会替你走路,但能阻止你在雾里绕圈还以为自己在前进。</p>"
    "<p>本章完整案例:某团队跳过诊断连开三个新工具,第一周看起来很忙,"
    "三个月后同一问题换了三套皮肤仍未解决。教训是延迟诊断比假速度更便宜。</p>"
    '<p class="src-note">本章出处:第1章</p></section>'
    f'<section class="bd-chapter" id="ch-2" data-source="第2章"><h3>{GOOD_TITLE_2}</h3>'
    "<p>坡道开场:没有复盘回路的行动,只是换了文雅词汇的赌博。</p>"
    "<p>本章完整案例:把每次行动写成假设-可观察信号-终止条件三栏。"
    "信号缺失就停,终止条件触发就回滚。清单比动员演讲更能把现实请回房间。</p>"
    '<p class="src-note">本章出处:第2章</p></section>'
)
MINDMAP_JSON = (
    '{"layout":"chapter-span","nodeData":{"id":"root","topic":"Tiny Compass","root":true,"children":['
    '{"id":"p1","topic":"地图优先","children":['
    '{"id":"l1","topic":"假速度更贵","tags":["假速度比停下来更贵所以地图必须先于捷径","第1章"],'
    '"hyperLink":"#ch-1","expanded":false,"children":['
    '{"id":"l1-m","topic":"诊断门槛","_src":"第1章·mental_model"}]},'
    '{"id":"l2","topic":"目的地一句话","tags":["写不清目的地就不要打开新工具","第1章"],"hyperLink":"#ch-1"}]},'
    '{"id":"p2","topic":"可回放行动","children":['
    '{"id":"l3","topic":"三栏实验","tags":["行动要写成可回放实验而不是靠意志硬刚","第2章"],'
    '"hyperLink":"#ch-2"}]}]}}'
)
SUB_ENTRIES = (
    '<a class="cb-author" href="#sub-author">Demo Author</a>'
    '<a class="views-entry" href="#sub-views">观点</a>'
)
AUTHOR_BODY = (
    '<button class="sub-back" data-sub-back>返回</button>'
    '<aside class="au-infobox">合成演示作者,无真实隐私</aside>'
    '<ol class="au-works-list"><li class="au-work au-work-this">The Tiny Compass</li>'
    '<li class="au-work">Other Demo Notes</li></ol>'
)
SUBPAGES = (
    f'<section class="subpage" id="sub-author" hidden>{AUTHOR_BODY}</section>'
    '<section class="subpage" id="sub-views" hidden>'
    '<button class="sub-back" data-sub-back>返回</button>'
    '<p data-source="第1章">演示用观点对照占位。</p></section>'
)


def build() -> str:
    tabs_html = "".join(
        f'<button class="tab" data-panel="{p}">{label}<span class="tab-sub">副</span></button>'
        for p, label in TABS
    )
    ci_cards = (
        '<article class="ci ci-primary" data-source="第1章">'
        '<p class="ci-idea">地图先于捷径</p><p class="ci-analogy">雾天里小真图胜过大装饰海报</p>'
        '<div class="ci-detail"><p class="ci-explain">先诊断再加速</p>'
        '<p class="ci-evidence">跳过诊断的团队会用一年还利息</p>'
        '<span class="ci-evlevel" data-level="confirmed">原文确认</span></div></article>'
        '<article class="ci" data-source="第2章"><p class="ci-idea">行动是可回放实验</p>'
        '<p class="ci-analogy">清单比动员演讲更诚实</p><div class="ci-detail">'
        '<p class="ci-explain">假设-信号-终止</p><p class="ci-evidence">第2章三栏结构</p>'
        '<span class="ci-evlevel" data-level="review">需复核</span></div></article>'
    )
    banner = (
        f'<header class="cb-banner">{COVER}'
        '<p class="cb-intro">这本演示小册只做一件事:提醒你先写清目的地,再谈速度。</p>'
        '<a class="cb-author" href="#sub-author">Demo Author</a></header>'
    )
    hero = (
        '<section class="hero"><p class="eyebrow">如何在雾里少绕一圈?</p>'
        "<h1>带一只小罗盘,不要背一座地图博物馆</h1></section>"
    )
    napkin = (
        f'<div class="note bd-napkin" data-source="全书">'
        f'<p class="formula">Progress = Map × Feedback − FalseSpeed</p>'
        f'<p class="formula-read">{FORMULA_READ}</p><p>{NAPKIN_ONE_LINER}</p></div>'
    )
    mindmap = (
        '<div class="bd-mindmap-wrap"><script type="application/json" id="bd-mindmap-data">'
        f"{MINDMAP_JSON}</script><div id=\"bd-mindmap\"></div></div>"
    )
    coreideas = f'<div class="bd-coreideas"><div class="ci-list">{ci_cards}</div></div>'
    soul = '<div class="soul-block" data-source="第1章">书魂:小而真,胜过大而空</div>'
    toc = (
        '<div class="chapter-toc"><span class="toc-progress">已读 0/2</span>'
        '<button class="toc-expand" data-toc-toggle>全部展开</button>'
        '<button class="toc-row" data-ch="1">章一</button>'
        '<button class="toc-row" data-ch="2">章二</button></div>'
    )
    chapters = f'<div class="bd-chapters">{GOOD_CH}</div>'
    quotes = (
        '<div class="quote-wall"><figure class="qw-card" data-source="第2章">'
        "carry a tiny compass, not a museum of maps</figure></div>"
    )
    verdict = (
        '<div class="verdict-bar" data-source="全书">'
        "演示册观点清楚,证据为合成叙事,可信作方法提醒而非学术主张</div>"
    )
    arg = '<div class="arg-restate" data-source="全书">先地图后行动,行动必须可回放</div>'
    tensions = '<div class="tensions"><article class="tn-row" data-source="第1章">速度⟷诊断</article></div>'
    crit = (
        '<div class="crit-quad"><div class="cq-object" data-source="第2章">'
        "清单可能变成官僚形式主义</div></div>"
    )
    rules = (
        '<div class="rules"><article class="rule-card" data-source="第1章">'
        "写不清目的地就不要开新工具</article></div>"
    )
    models = (
        '<div class="models"><article class="model-drawer" data-source="第2章">'
        "假设-信号-终止三栏</article></div>"
    )
    questions = (
        '<div class="questions"><article class="question" data-source="第2章">'
        "本周哪件事其实没有信号?</article></div>"
    )
    glance = napkin + mindmap + coreideas + soul + '<a class="next-cta" data-panel="panel-full">下一步</a>'
    full = toc + chapters + quotes + '<a class="next-cta" data-panel="panel-judge">下一步</a>'
    judge = (
        verdict + arg + tensions + crit + SUB_ENTRIES
        + '<a class="next-cta" data-panel="panel-action">下一步</a>'
    )
    action = (
        rules + models + questions
        + '<div class="chain" data-chain><div class="chain-step">'
        '<div class="chain-detail" data-source="第1章">'
        "先用一句话写下本周唯一目的地,贴在工具栏上方,每次想新开工具先读这句。"
        "</div></div></div>"
        + '<a class="next-cta" data-panel="panel-extend">下一步</a>'
    )
    footer = (
        '<footer class="footer">AI 拆书是地图不是目的地 · mini-book smoke showcase · original demo text'
        "</footer>"
    )
    extra = "".join('<span data-source="第1章"></span>' for _ in range(12))
    return (
        '<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">'
        "<title>The Tiny Compass · mini showcase</title>"
        f"<style>{TOKENS}</style></head><body data-theme=\"paper\">"
        f"{banner}{hero}"
        f'<nav class="tabs" id="bd-tabs">{tabs_html}</nav>'
        f'<section class="panel on" id="panel-glance">{glance}'
        f'<p class="src-note">出处常显</p>{extra}</section>'
        f'<section class="panel" id="panel-full">{full}</section>'
        f'<section class="panel" id="panel-judge">{judge}</section>'
        f'<section class="panel" id="panel-action">{action}</section>'
        '<section class="panel" id="panel-extend">'
        '<p class="extend-pointer">延伸:下周只带一只小罗盘复盘一次。</p></section>'
        f"{SUBPAGES}{footer}</body></html>"
    )


def main() -> int:
    html = build()
    violations = lint_html(html)
    out = Path(__file__).with_name("showcase.html")
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    if violations:
        print(f"lint FAIL ({len(violations)}):")
        for item in violations:
            print(" -", item)
        return 1
    print("lint PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
