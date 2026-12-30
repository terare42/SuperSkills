"""Build docs/index.html (English) and docs/tr/index.html (Turkish),
and the skill lists in README.md. Descriptions: tools/data/descriptions.txt."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/terare42/SuperSkills"
SITE = "https://terare42.github.io/SuperSkills/"

GROUPS = [
    ("Entry", "Giriş", "Router Craft"),
    ("Data and state", "Veri ve durum", "Database Search-Engine Distributed-Systems Git Blockchain BitTorrent-Client Core-Algorithms"),
    ("Services and network", "Servisler ve ağ", "Web-Server Backend-Services Network-Stack Protocols-Parsers Bot"),
    ("Web client", "Web istemcisi", "Frontend-Framework Web-Browser Template-Engine"),
    ("Languages and tools", "Diller ve araçlar", "Programming-Language Regex-Engine Command-Line-Tool Shell Text-Editor Dev-Tools"),
    ("Systems", "Sistemler", "Operating-System Docker Memory-Allocator Emulator-VM Processor Systems-Tools"),
    ("Graphics and simulation", "Grafik ve simülasyon", "3D-Renderer Game Physics-Engine Voxel-Engine Augmented-Reality"),
    ("Machine learning", "Makine öğrenmesi", "AI-Model Neural-Network Visual-Recognition Applied-ML"),
]

ABOUT = {}
for line in (ROOT / "tools/data/descriptions.txt").read_text(encoding="utf-8").splitlines():
    name, en, tr = line.split(" | ")
    assert name not in ABOUT, name
    ABOUT[name] = {"en": en, "tr": tr}

EN = dict(
    lang="en", up="", other="tr/", other_name="Türkçe", other_lang="tr",
    title="SuperSkills: 38 skills for Claude Code",
    desc="38 Claude Code skills distilled from the build-your-own-x tutorials: how databases, compilers, kernels and games work inside, and where they break.",
    h1="Know how it works.<br>Then build it.",
    lead="SuperSkills gives Claude Code 38 skills about the inside of real software: databases, compilers, operating systems, games, neural networks.",
    watch="Watch in Turkish", video="superskills-en.mp4", poster="poster-en.jpg", vlabel="SuperSkills introduction video in English, 54 seconds, with captions",
    in_h="What a skill holds",
    in_p="Every domain skill has the same parts. These lines come from <a href='%s'>Database</a>." % (REPO + "/blob/main/plugins/SuperSkill/skills/Database/SKILL.md"),
    parts=[("Core model", "The one idea that the rest follows from.", "Make the new state durable first, then flip one small pointer to it."),
           ("Build order", "Steps, each with something that proves it.", "Pager. Prove: insert, exit, reopen, row still there."),
           ("Traps", "Found by symptom, with cause and fix.", "New file is missing after a crash? Only the file was fsynced. Fsync the parent directory too."),
           ("Invariants", "What must stay true after every operation.", "Every page has exactly one owner.")],
    r_h="You do not pick the skill", r_p="Describe the job as usual. Router looks for the hard part of the request, opens the skill for it, and adds a second or third only when its condition holds.",
    routes=[("The bot replies twice", "Bot", "One fault, one skill."),
            ("A Telegram bot that answers from my documents", "Bot AI-Model", "AI-Model joins because a model writes the answers."),
            ("Write a Minecraft-like game", "Voxel-Engine 3D-Renderer Game", "Three is the most it opens.")],
    n_h="What's new in 2.0", n_l="All release notes", share="Share", shared="Link copied",
    news=["Router now names every skill, what each one is for, which skill to take instead, and which one to open with it and when.",
          "Eleven whole projects, such as a Redis clone or a container runtime, have their skills listed.",
          "A check refuses the repository if a skill is missing from that map.",
          "Measured on 40 requests: the right skills were opened for 40, up from 39. A smaller model stayed at 39. The gain is small; the old Router was already good at this."],
    s_h="All 38 skills", s_p="Each name opens the skill on GitHub.",
    i_h="Install", i_p="Using SuperSkills needs written permission. Ask by <a href='%s/issues/new?template=permission.yml'>opening an issue</a>. With permission, run these two commands and start a new session." % REPO,
    l_h="Limits", l_p="The source list has 383 tutorials. All of them are filed under a skill, but they were sampled, not all read, and their code was not run. In our small tests the strongest model scored the same with and without the skills.",
    c_h="Licence", c_p="All rights reserved. You may view this work; copying, using or changing it needs written permission. <a href='%s/blob/main/LICENSE'>Read the licence</a>." % REPO,
    foot="Source list: <a href='https://github.com/codecrafters-io/build-your-own-x'>build-your-own-x</a>. The tutorials belong to their authors. Voice: <a href='https://elevenlabs.io'>ElevenLabs</a>.",
    gh="View on GitHub", copy="Copy", copied="Copied", skip="Skip to content")

TR = dict(
    lang="tr", up="../", other="../", other_name="English", other_lang="en",
    title="SuperSkills: Claude Code için 38 skill",
    desc="build-your-own-x derslerinden süzülmüş 38 Claude Code skill'i: veri tabanı, derleyici, işletim sistemi ve oyunlar içeride nasıl çalışır, nerede bozulur.",
    h1="Önce nasıl çalıştığını bil.<br>Sonra yap.",
    lead="SuperSkills, Claude Code'a yazılımın içini anlatan 38 skill verir: veri tabanları, derleyiciler, işletim sistemleri, oyunlar, sinir ağları.",
    watch="İngilizce izle", video="superskills-tr.mp4", poster="poster-tr.jpg", vlabel="Türkçe SuperSkills tanıtım videosu, 51 saniye, altyazılı",
    in_h="Bir skill'in içinde ne var",
    in_p="Her alan skill'i aynı parçalardan oluşur. Skill'ler İngilizce yazıldı; aşağıdaki satırlar <a href='%s'>Database</a> skill'inden çevrildi." % (REPO + "/blob/main/plugins/SuperSkill/skills/Database/SKILL.md"),
    parts=[("Temel model", "Geri kalan her şeyin dayandığı tek fikir.", "Önce yeni durumu kalıcı yap, sonra küçük bir işaretçiyi ona çevir."),
           ("Yapım sırası", "Her adımın yanında onu kanıtlayan bir deneme.", "Sayfalayıcı. Kanıt: ekle, çık, yeniden aç, satır hâlâ orada."),
           ("Tuzaklar", "Belirtiye göre bulunur; nedeni ve çözümü yanında.", "Çökmeden sonra yeni dosya yok mu? Yalnız dosya diske indirilmiş. Üst klasörü de fsync et."),
           ("Değişmezler", "Her işlemden sonra doğru kalması gerekenler.", "Her sayfanın tam olarak bir sahibi vardır.")],
    r_h="Skill'i sen seçmezsin", r_p="İşini her zamanki gibi anlat. Router isteğin zor kısmını arar, ona uyan skill'i açar; ikinci ya da üçüncüyü yalnız koşulu tutuyorsa ekler.",
    routes=[("Bot iki kez cevap veriyor", "Bot", "Tek arıza, tek skill."),
            ("Belgelerimden cevap veren bir Telegram botu", "Bot AI-Model", "Cevabı bir model yazdığı için AI-Model de açılır."),
            ("Minecraft benzeri bir oyun yaz", "Voxel-Engine 3D-Renderer Game", "En fazla üç skill açar.")],
    n_h="2.0'da neler yeni", n_l="Bütün güncelleme notları", share="Paylaş", shared="Bağlantı kopyalandı",
    news=["Router artık her skill'i adıyla yazıyor: ne işe yaradığı, yerine hangisinin seçileceği, yanında hangisinin ne zaman açılacağı.",
          "Redis kopyası ya da konteyner çalıştırıcı gibi on bir hazır proje için açılacak skill'ler belli.",
          "Bir skill bu haritada eksikse denetim depoyu geçirmiyor.",
          "40 istekle denendi: doğru skill'ler 40 istekte açıldı, önceki sürümde 39'du. Daha küçük modelde sayı 39'da kaldı. Fark küçük; eski Router bu işte zaten iyiydi."],
    s_h="38 skill'in tamamı", s_p="Her ad, skill'i GitHub'da açar.",
    i_h="Kurulum", i_p="SuperSkills'i kullanmak yazılı izne bağlıdır. İzin için <a href='%s/issues/new?template=permission.yml'>bir issue aç</a>. İznin varsa bu iki komutu çalıştırıp yeni bir oturum başlat." % REPO,
    l_h="Sınırları", l_p="Kaynak listede 383 ders var. Hepsi bir skill'in altına yerleştirildi, ama dersler örneklenerek okundu, tamamı okunmadı ve kodları çalıştırılmadı. Küçük denemelerimizde en güçlü model, skill'lerle ve skill'ler olmadan aynı puanı aldı.",
    c_h="Lisans", c_p="Bütün hakları saklıdır. Bu çalışmaya bakabilirsin; kopyalamak, kullanmak ya da değiştirmek yazılı izne bağlıdır. <a href='%s/blob/main/LICENSE'>Lisansı oku</a>." % REPO,
    foot="Kaynak liste: <a href='https://github.com/codecrafters-io/build-your-own-x'>build-your-own-x</a>. Dersler yazarlarına aittir. Ses: <a href='https://elevenlabs.io'>ElevenLabs</a>.",
    gh="GitHub'da gör", copy="Kopyala", copied="Kopyalandı", skip="İçeriğe geç")

MARK = (ROOT / "docs/media/mark.svg").read_text(encoding="utf-8").strip().replace('role="img" aria-label="SuperSkills"', 'class="mark" aria-hidden="true"')  # drawn by tools/logo.py

CSS = """
:root{--blue:#1c3fc4;--deep:#1731a0;--ink:#0a0d17;--sun:#ffc83d;--pale:#f5f8ff;--soft:#dbe3ff;--line:#5f7ce6}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--blue);color:var(--pale);font:400 1.125rem/1.6 Bahnschrift,"DIN Alternate","Segoe UI",system-ui,sans-serif}
a{color:inherit;text-decoration-thickness:1px;text-underline-offset:.2em}a:hover{color:var(--sun)}
:focus-visible{outline:3px solid var(--sun);outline-offset:3px}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;background:var(--ink);padding:.5rem 1rem;z-index:2}
.w{width:min(1160px,100% - 2.5rem);margin-inline:auto}
header.w{display:flex;align-items:center;gap:1.5rem;padding:1.25rem 0;font-size:1rem}
.hero{background:linear-gradient(#ffffff0d 1px,transparent 1px) 0 0/32px 32px,linear-gradient(90deg,#ffffff0d 1px,transparent 1px) 0 0/32px 32px;padding-bottom:5rem}
.top{display:grid;grid-template-columns:1fr auto;gap:2rem;align-items:center;padding:3rem 0}
h1{font-size:clamp(2.4rem,6.4vw,4.75rem);line-height:1.04;letter-spacing:-.02em;margin:0 0 1.25rem;text-wrap:balance}
h2{font-size:clamp(1.7rem,3.4vw,2.5rem);line-height:1.15;letter-spacing:-.01em;margin:0 0 .75rem;text-wrap:balance}
p{max-width:62ch;margin:0 0 1rem}.lead{font-size:clamp(1.125rem,2vw,1.35rem);color:var(--soft)}
.mark{width:clamp(150px,22vw,250px);height:auto}
header img{display:block;height:44px;width:auto}header a:first-child{margin-right:auto}
video{display:block;width:100%;aspect-ratio:16/9;background:var(--ink);border:1px solid var(--line);border-radius:6px}
.under{display:flex;flex-wrap:wrap;gap:.75rem 1.5rem;align-items:center;margin-top:1.25rem}
.btn{background:var(--sun);color:var(--ink);padding:.7rem 1.25rem;border-radius:4px;text-decoration:none;font-weight:600}.btn:hover{background:#fff;color:var(--ink)}
section{padding:5rem 0}.dark{background:var(--ink)}
dl{margin:2.5rem 0 0;border-top:1px solid #2b3556}
dl div{display:grid;grid-template-columns:11rem 1fr 1.35fr;gap:.5rem 2rem;padding:1.35rem 0;border-bottom:1px solid #2b3556}
dt{font-weight:600;color:var(--sun);font-size:1.25rem}dd{margin:0;color:#b9c3e6}dd+dd{color:var(--pale)}
.route{display:flex;flex-wrap:wrap;align-items:center;gap:.75rem 1rem;margin-top:1.25rem}.route p{margin:0;color:var(--soft)}
.news{display:grid;gap:.6rem;max-width:62ch;margin:1.5rem 0;list-style:disc;padding-left:1.2rem}.news li{display:list-item}
.route span{padding:.7rem 1.1rem;border-radius:4px;border:1px solid var(--line);background:var(--deep)}
.route .q{background:var(--pale);color:var(--ink)}.route .r{background:var(--sun);color:var(--ink);font-weight:600;border-color:var(--sun)}
.groups{margin-top:2.5rem;border-top:1px solid var(--line)}
.groups>div{display:grid;grid-template-columns:14rem 1fr;gap:.75rem 2rem;padding:1.1rem 0;border-bottom:1px solid var(--line)}
h3{margin:0;font-size:1.125rem;font-weight:600;line-height:2rem}
ul{list-style:none;margin:0;padding:0;display:grid;gap:.9rem}
li{display:grid;grid-template-columns:13rem 1fr;gap:.25rem 1.5rem;align-items:start}li p{margin:0;color:var(--soft);line-height:1.5;padding-top:.2rem}
li a{justify-self:start;padding:.25rem .75rem;background:var(--deep);border:1px solid var(--line);border-radius:3px;text-decoration:none;font-size:1rem}
li a:hover{background:var(--sun);color:var(--ink);border-color:var(--sun)}
.cmd{display:flex;align-items:start;gap:1rem;background:#05070e;border:1px solid #2b3556;border-radius:6px;padding:1rem 1.25rem;margin:1.5rem 0 0}
pre{margin:0;flex:1;overflow-x:auto;font:400 1rem/1.8 "Cascadia Mono",Consolas,ui-monospace,monospace}
button{font:inherit;font-size:1rem;background:none;color:var(--pale);border:1px solid #5a6896;border-radius:4px;padding:.3rem .9rem;cursor:pointer}button:hover{border-color:var(--sun);color:var(--sun)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:2.5rem;margin-top:4rem}.two h2{font-size:1.5rem}.two p{color:#c6cfee}
footer{background:var(--ink);border-top:1px solid #2b3556;padding:1.75rem 0;font-size:1rem;color:#b9c3e6}footer p{margin:0;max-width:none}
@media(max-width:760px){.top{grid-template-columns:1fr;padding:1.5rem 0 2rem}.top .mark{grid-row:1;width:130px}section{padding:3.5rem 0}
dl div,.groups>div,li,.two{grid-template-columns:1fr}.cmd{flex-direction:column}pre{width:100%}header.w{gap:1rem}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;scroll-behavior:auto!important}}
"""

def page(t):
    m = t["up"] + "media/"
    url = SITE + ("tr/" if t["lang"] == "tr" else "")
    parts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd><dd>{c}</dd></div>" for a, b, c in t["parts"])
    routes = "".join(f'<div class="route"><span class="q">{q}</span>→' + "".join(f"<span>{n}</span>" for n in names.split()) + f"<p>{why}</p></div>" for q, names, why in t["routes"])
    news = "".join(f"<li>{x}</li>" for x in t["news"])
    groups = ""
    for en, tr, names in GROUPS:
        li = "".join(f'<li><a href="{REPO}/blob/main/plugins/SuperSkill/skills/{n}/SKILL.md">{n}</a><p>{ABOUT[n][t["lang"]]}</p></li>' for n in names.split())
        groups += f"<div><h3>{tr if t['lang'] == 'tr' else en}</h3><ul>{li}</ul></div>"
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#1c3fc4">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}"><link rel="alternate" hreflang="tr" href="{SITE}tr/">
<meta property="og:type" content="website"><meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}media/social.png"><meta property="og:image:width" content="1280"><meta property="og:image:height" content="640"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{m}icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{m}icon.png">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<div class="hero">
<header class="w"><a href="#main"><img src="{m}logo-dark.svg" alt="SuperSkills" width="264" height="44"></a><a href="{REPO}">GitHub</a><a href="{t['other']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_name']}</a></header>
<main id="main" class="w">
<div class="top"><div><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p></div>{MARK}</div>
<video id="video" controls playsinline preload="metadata" poster="{m}{t['poster']}" aria-label="{t['vlabel']}"><source src="{m}{t['video']}" type="video/mp4"></video>
<div class="under"><a class="btn" href="{REPO}">{t['gh']}</a><button type="button" id="s">{t['share']}</button><a href="{t['other']}">{t['watch']}</a></div>
</main>
</div>
<section class="dark"><div class="w"><h2>{t['in_h']}</h2><p>{t['in_p']}</p><dl>{parts}</dl></div></section>
<section><div class="w"><h2>{t['r_h']}</h2><p>{t['r_p']}</p>
{routes}</div></section>
<section style="padding-top:0"><div class="w"><h2>{t['s_h']}</h2><p>{t['s_p']}</p><div class="groups">{groups}</div></div></section>
<section style="padding-top:0" id="new"><div class="w"><h2>{t['n_h']}</h2><ul class="news">{news}</ul><p><a href="{REPO}/blob/main/CHANGELOG.md">{t['n_l']}</a></p></div></section>
<section class="dark"><div class="w"><h2>{t['i_h']}</h2><p>{t['i_p']}</p>
<div class="cmd"><pre id="c">claude plugin marketplace add terare42/SuperSkills
claude plugin install SuperSkill@SuperSkills</pre><button type="button" id="b">{t['copy']}</button></div>
<div class="two"><div><h2>{t['l_h']}</h2><p>{t['l_p']}</p></div><div><h2>{t['c_h']}</h2><p>{t['c_p']}</p></div></div></div></section>
<footer><div class="w"><p>© 2026 terare42. {t['foot']}</p></div></footer>
<script>b.onclick=async()=>{{await navigator.clipboard.writeText(c.textContent);b.textContent="{t['copied']}";setTimeout(()=>b.textContent="{t['copy']}",1500)}}
s.onclick=async()=>{{const u="{url}";if(navigator.share)return navigator.share({{title:document.title,url:u}}).catch(()=>{{}});await navigator.clipboard.writeText(u);s.textContent="{t['shared']}";setTimeout(()=>s.textContent="{t['share']}",1500)}}</script>
</body>
</html>
"""

skills = {p.name for p in (ROOT / "plugins/SuperSkill/skills").iterdir() if p.is_dir()}
listed = [n for g in GROUPS for n in g[2].split()]
assert skills == set(listed) == set(ABOUT) and len(listed) == len(skills), skills ^ set(listed)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for lang, head in (("en", "| Skill | What it helps with |"), ("tr", "| Skill | Ne işe yarar |")):
    out = ""
    for en, tr, names in GROUPS:
        rows = "".join(f"| [{n}](plugins/SuperSkill/skills/{n}/SKILL.md) | {ABOUT[n][lang]} |\n" for n in names.split())
        out += f"\n**{tr if lang == 'tr' else en}**\n\n{head}\n|---|---|\n{rows}"
    readme, hits = re.subn(f"(<!-- skills:{lang} -->\n).*?(\n<!-- /skills:{lang} -->)", lambda m: m[1] + out + m[2], readme, flags=re.S)
    assert hits == 1, lang
(ROOT / "README.md").write_text(readme, encoding="utf-8", newline="\n")
docs = ROOT / "docs"
(docs / "tr").mkdir(exist_ok=True)
(docs / "index.html").write_text(page(EN), encoding="utf-8", newline="\n")
(docs / "tr/index.html").write_text(page(TR), encoding="utf-8", newline="\n")
(docs / ".nojekyll").write_text("")
print("ok", len(listed))
