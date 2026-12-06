"""Arayüze eklenen küçük animasyonlu maskotlar (yalnızca CSS, JavaScript yok).

Kullanım (app.py):
    from maskotlar import maskotlari_goster
    maskotlari_goster()

Kendi görsellerinizi eklemek için dosyaları `assets/maskotlar/` klasörüne şu adlarla koyun:
    orumcek.png | disiz.png | baymax.png | tsubasa.png   (png, gif, webp veya svg olabilir)
Dosya yoksa yerine basit yer tutucu çizim kullanılır.
"""
import base64
from pathlib import Path

import streamlit as st

ASSET_DIR = Path(__file__).parent / "assets" / "maskotlar"
UZANTILAR = ("png", "webp", "gif", "svg")
MIME = {"png": "image/png", "webp": "image/webp", "gif": "image/gif", "svg": "image/svg+xml"}

# ---- Yer tutucu çizimler (özgün, basit şekiller; kendi görselinizle değiştirilir) ----
PLACEHOLDER_SVG = {
    "orumcek": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 130'>
<circle cx='50' cy='28' r='20' fill='#d62828'/><ellipse cx='42' cy='28' rx='6' ry='8' fill='#fff'/>
<ellipse cx='58' cy='28' rx='6' ry='8' fill='#fff'/><rect x='30' y='46' width='40' height='46' rx='14' fill='#1d4ed8'/>
<rect x='30' y='46' width='40' height='20' rx='10' fill='#d62828'/>
<rect x='16' y='50' width='12' height='34' rx='6' fill='#d62828'/><rect x='72' y='50' width='12' height='34' rx='6' fill='#d62828'/>
<rect x='34' y='88' width='13' height='34' rx='6' fill='#1d4ed8'/><rect x='53' y='88' width='13' height='34' rx='6' fill='#1d4ed8'/></svg>""",
    "disiz": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 140 100'>
<path d='M10 80 Q30 60 50 70 L50 90 Q30 95 10 80Z' fill='#1f2937'/>
<ellipse cx='70' cy='65' rx='32' ry='22' fill='#111827'/><circle cx='100' cy='45' r='20' fill='#111827'/>
<circle cx='106' cy='42' r='7' fill='#a3e635'/><circle cx='107' cy='42' r='3' fill='#111'/>
<path d='M60 50 L40 15 L80 42Z' fill='#374151'/><path d='M82 28 L92 10 L98 28Z' fill='#111827'/>
<rect x='55' y='80' width='10' height='16' rx='4' fill='#111827'/><rect x='80' y='80' width='10' height='16' rx='4' fill='#111827'/></svg>""",
    "baymax": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 130'>
<ellipse cx='50' cy='80' rx='36' ry='42' fill='#f8fafc' stroke='#cbd5e1' stroke-width='3'/>
<ellipse cx='50' cy='28' rx='20' ry='16' fill='#f8fafc' stroke='#cbd5e1' stroke-width='3'/>
<circle cx='42' cy='28' r='3' fill='#111'/><circle cx='58' cy='28' r='3' fill='#111'/><line x1='42' y1='28' x2='58' y2='28' stroke='#111' stroke-width='2'/>
<ellipse cx='15' cy='80' rx='9' ry='24' fill='#f8fafc' stroke='#cbd5e1' stroke-width='3'/>
<ellipse cx='85' cy='80' rx='9' ry='24' fill='#f8fafc' stroke='#cbd5e1' stroke-width='3'/></svg>""",
    "tsubasa": """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 140'>
<circle cx='50' cy='20' r='16' fill='#f5c9a0'/><path d='M34 18 Q50 -6 66 18 Q50 8 34 18Z' fill='#111827'/>
<rect x='30' y='38' width='40' height='44' rx='10' fill='#2563eb'/><rect x='14' y='42' width='14' height='30' rx='6' fill='#2563eb'/>
<rect x='72' y='42' width='14' height='30' rx='6' fill='#2563eb'/><rect x='32' y='80' width='15' height='40' rx='6' fill='#fff'/>
<rect x='53' y='80' width='15' height='40' rx='6' fill='#fff'/><rect x='30' y='118' width='19' height='12' rx='5' fill='#111827'/>
<rect x='51' y='118' width='19' height='12' rx='5' fill='#111827'/></svg>""",
}


def _gorsel_uri(ad: str) -> str:
    """assets/maskotlar/<ad>.* varsa onu, yoksa yer tutucuyu data-URI olarak döndürür."""
    for uzanti in UZANTILAR:
        yol = ASSET_DIR / f"{ad}.{uzanti}"
        if yol.exists():
            return f"data:{MIME[uzanti]};base64,{base64.b64encode(yol.read_bytes()).decode()}"
    svg = PLACEHOLDER_SVG[ad].encode()
    return f"data:image/svg+xml;base64,{base64.b64encode(svg).decode()}"


CSS = """
<style>
.mk-layer{position:fixed;inset:0;pointer-events:none;z-index:99;overflow:hidden}
.mk-layer img{display:block;width:100%;height:auto;user-select:none}
.mk{position:absolute}

/* 1) Örümcek: tepeden ağıyla iner, sallanır, geri çıkar (16 sn döngü) */
.mk-orumcek{top:0;right:7%;width:76px;animation:mk-ip-iner 16s ease-in-out infinite}
.mk-orumcek .ip{position:absolute;left:50%;bottom:55%;width:2px;height:100vh;
  background:linear-gradient(#fff9,#ddd);transform:translateX(-50%)}
.mk-orumcek img{transform-origin:50% 0;animation:mk-sallan 2.4s ease-in-out infinite}
@keyframes mk-ip-iner{
  0%,4%{transform:translateY(-130%)}
  14%{transform:translateY(24vh)} 17%{transform:translateY(21vh)} 20%{transform:translateY(23vh)}
  42%{transform:translateY(23vh)} 52%,100%{transform:translateY(-130%)}}
@keyframes mk-sallan{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}

/* 2) Dişsiz: altta, hafif süzülür, ara sıra zıplar */
.mk-disiz{bottom:8px;right:17%;width:92px;animation:mk-sizil 3.2s ease-in-out infinite}
.mk-disiz img{animation:mk-ziplat 12s ease-in-out infinite}
@keyframes mk-sizil{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-8px) rotate(2deg)}}
@keyframes mk-ziplat{0%,80%,100%{transform:translateY(0)}86%{transform:translateY(-34px) scaleX(-1)}92%{transform:translateY(0) scaleX(-1)}}

/* 3) Baymax: yavaş nefes alır, el sallar gibi yatıp kalkar */
.mk-baymax{bottom:0;right:1.5%;width:84px;transform-origin:50% 100%;animation:mk-nefes 4.5s ease-in-out infinite}
@keyframes mk-nefes{0%,100%{transform:scale(1,1) rotate(0)}40%{transform:scale(1.04,.97) rotate(-3deg)}
  70%{transform:scale(.99,1.03) rotate(3deg)}}

/* 4) Tsubasa: top sürer; top zıplar ve ileri geri yuvarlanır */
.mk-tsubasa{bottom:0;right:29%;width:60px;animation:mk-kosu .5s ease-in-out infinite alternate}
.mk-top{position:absolute;bottom:0;left:-30px;width:20px;height:20px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#fff 0 35%,#d1d5db 36% 100%);box-shadow:inset -3px -3px 0 #0003;
  animation:mk-top-ziplar 1s ease-in infinite,mk-top-yuvarlan 6s ease-in-out infinite}
@keyframes mk-kosu{from{transform:translateY(0) rotate(-1.5deg)}to{transform:translateY(-5px) rotate(1.5deg)}}
@keyframes mk-top-ziplar{0%,100%{bottom:0}50%{bottom:34px;animation-timing-function:ease-out}}
@keyframes mk-top-yuvarlan{0%,100%{left:-30px}50%{left:-70px}}

/* Dar ekranda gizle; hareket azaltma tercihine saygı göster */
@media (max-width:900px){.mk-layer{display:none}}
@media (prefers-reduced-motion:reduce){.mk-layer *{animation:none!important}.mk-orumcek{display:none}}
</style>
"""


def maskotlari_goster(aktif: bool = True) -> None:
    """Maskotları sayfaya ekler. app.py içinde st.title()'dan sonra bir kez çağırın."""
    if not aktif:
        return
    img = {ad: _gorsel_uri(ad) for ad in PLACEHOLDER_SVG}
    html = f"""{CSS}
<div class="mk-layer" aria-hidden="true">
  <div class="mk mk-orumcek"><div class="ip"></div><img src="{img['orumcek']}" alt=""></div>
  <div class="mk mk-disiz"><img src="{img['disiz']}" alt=""></div>
  <div class="mk mk-tsubasa"><div class="mk-top"></div><img src="{img['tsubasa']}" alt=""></div>
  <div class="mk mk-baymax"><img src="{img['baymax']}" alt=""></div>
</div>"""
    st.markdown(html, unsafe_allow_html=True)
