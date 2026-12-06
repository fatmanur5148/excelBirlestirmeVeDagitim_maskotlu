"""Arayüze eklenen küçük animasyonlu maskotlar (yalnızca CSS, JavaScript yok).

Kullanım (app.py):
    from maskotlar import maskotlari_goster
    maskotlari_goster()

Görseller `assets/maskotlar/` klasöründen okunur (şeffaf PNG):
    orumcek.png | disiz.png | baymax.png | tsubasa.png
Başka görsel koyarsanız aynı adı verin. Not: Dişsiz'in kanat çırpması görselin
oranına göre kesilmiş bölgelerle yapılır (aşağıda --dz-sol / --dz-sag); farklı bir
Dişsiz görseli koyarsanız o iki değeri güncelleyin.
"""
import base64
from pathlib import Path

import streamlit as st

ASSET_DIR = Path(__file__).parent / "assets" / "maskotlar"
ADLAR = ("orumcek", "disiz", "baymax", "tsubasa")
MIME = {"png": "image/png", "webp": "image/webp", "gif": "image/gif", "svg": "image/svg+xml"}


def _gorsel_uri(ad: str) -> str | None:
    for uzanti, mime in MIME.items():
        yol = ASSET_DIR / f"{ad}.{uzanti}"
        if yol.exists():
            return f"data:{mime};base64,{base64.b64encode(yol.read_bytes()).decode()}"
    return None


CSS = """
<style>
.mk-layer{position:fixed;inset:0;pointer-events:none;z-index:99;overflow:hidden}
.mk-layer *{box-sizing:border-box}
.mk-img{background-repeat:no-repeat;background-size:100% 100%;width:100%;height:100%}
.mk-golge{position:absolute;left:12%;right:12%;bottom:-4px;height:10px;border-radius:50%;
  background:radial-gradient(#0006,#0000 70%);transform-origin:50% 50%}

/* ============ 1) ÖRÜMCEK — ağıyla sarkaç gibi sallanarak iner ============ */
.mk-sp{position:absolute;top:0;right:9%;width:0;height:0;transform-origin:0 0;
  animation:sp-sarkac 5s ease-in-out infinite}
.mk-sp-ip{width:2px;margin-left:-1px;height:0;background:linear-gradient(90deg,#fff,#cfd4da);
  box-shadow:0 0 2px #0004;animation:sp-boy 22s cubic-bezier(.3,.1,.3,1) infinite}
.mk-sp-govde{position:relative;width:92px;aspect-ratio:240/299;margin-left:-83px;margin-top:-140px;
  transform-origin:90% 3%;animation:sp-gizle 22s cubic-bezier(.3,.1,.3,1) infinite,sp-salla 5s ease-in-out -.5s infinite}
.mk-sp-govde .mk-img{background-image:var(--img-orumcek);filter:drop-shadow(2px 4px 4px #0003)}
@keyframes sp-sarkac{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes sp-salla{0%,100%{transform:rotate(9deg)}50%{transform:rotate(-9deg)}}
@keyframes sp-boy{0%,3%{height:0}13%{height:31vh}16%{height:27vh}19%,58%{height:29vh}70%,100%{height:0}}
@keyframes sp-gizle{0%,3%{margin-top:-140px}13%,58%{margin-top:0}70%,100%{margin-top:-140px}}

/* ============ 2) DİŞSİZ — altta uçar, kanatlarını çırpar ============ */
.mk-dz-yol{position:absolute;left:0;bottom:70px;animation:dz-yol 38s linear infinite}
.mk-dz-dalga{animation:dz-dalga 3.4s ease-in-out infinite}
.mk-dz-yon{animation:dz-yon 38s steps(1,end) infinite}
.mk-dz{position:relative;width:150px;aspect-ratio:420/277;
  --dz-sol:polygon(0 0,17% 0,18% 43%,19% 68%,21% 78%,0 78%);
  --dz-sag:polygon(49% 38%,100% 0,100% 62%,80% 62%,66% 70%,52% 60%,49% 58%);
  --dz-govde:polygon(17% 0,49% 0,49% 38%,49% 58%,52% 60%,66% 70%,80% 62%,100% 62%,100% 100%,0 100%,0 78%,21% 78%,19% 68%,18% 43%);
  animation:dz-govde .55s ease-in-out infinite alternate}
.mk-dz>div{position:absolute;inset:0;background:var(--img-disiz) no-repeat;background-size:100% 100%}
.mk-dz .g{clip-path:var(--dz-govde)}
.mk-dz .l{clip-path:var(--dz-sol);transform-origin:19% 55%;animation:dz-sol .55s ease-in-out infinite alternate}
.mk-dz .r{clip-path:var(--dz-sag);transform-origin:49% 52%;animation:dz-sag .55s ease-in-out infinite alternate}
@keyframes dz-sol{from{transform:rotate(14deg)}to{transform:rotate(-10deg)}}
@keyframes dz-sag{from{transform:rotate(-14deg)}to{transform:rotate(10deg)}}
@keyframes dz-govde{from{transform:translateY(5px) rotate(-1.5deg)}to{transform:translateY(-5px) rotate(1.5deg)}}
@keyframes dz-dalga{0%,100%{transform:translateY(0)}50%{transform:translateY(-46px)}}
@keyframes dz-yol{0%,4%{transform:translateX(-22vw)}44%{transform:translateX(104vw)}
  54%,58%{transform:translateX(104vw)}98%,100%{transform:translateX(-22vw)}}
@keyframes dz-yon{0%{transform:scaleX(1)}50%{transform:scaleX(-1)}100%{transform:scaleX(-1)}}

/* ============ 3) BAYMAX — yavaşça sallanarak gezinir ============ */
.mk-bm-yol{position:absolute;bottom:2px;right:2%;width:82px;animation:bm-yol 24s linear infinite}
.mk-bm-yon{animation:bm-yon 24s steps(1,end) infinite}
.mk-bm{position:relative;aspect-ratio:220/277;transform-origin:50% 100%;animation:bm-yuru 1.7s ease-in-out infinite}
.mk-bm .mk-img{background-image:var(--img-baymax);transform-origin:50% 100%;animation:bm-nefes 4s ease-in-out infinite;
  filter:drop-shadow(0 3px 3px #0002)}
@keyframes bm-yol{0%,6%{transform:translateX(0)}46%,52%{transform:translateX(-170px)}92%,100%{transform:translateX(0)}}
@keyframes bm-yon{0%,50%{transform:scaleX(1)}51%,100%{transform:scaleX(-1)}}
@keyframes bm-yuru{0%,100%{transform:rotate(-4deg) translateY(0)}25%{transform:rotate(0) translateY(-4px)}
  50%{transform:rotate(4deg) translateY(0)}75%{transform:rotate(0) translateY(-4px)}}
@keyframes bm-nefes{0%,100%{transform:scale(1,1)}50%{transform:scale(1.035,.985)}}

/* ============ 4) TSUBASA — zıplaya zıplaya koşar, ara sıra şut atar ============ */
.mk-ts-yol{position:absolute;bottom:2px;left:46vw;width:68px;animation:ts-yol 16s linear infinite}
.mk-ts-yon{animation:ts-yon 16s steps(1,end) infinite}
.mk-ts{position:relative;aspect-ratio:220/330;transform-origin:50% 100%;animation:ts-zipla .46s ease-out infinite alternate}
.mk-ts .mk-img{background-image:var(--img-tsubasa);filter:drop-shadow(0 3px 3px #0002);transform-origin:50% 100%;
  animation:ts-sut 16s ease-in-out infinite}
.mk-ts-yol .mk-golge{animation:ts-golge .46s ease-out infinite alternate}
@keyframes ts-yol{0%{transform:translateX(0)}40%,50%{transform:translateX(24vw)}90%,100%{transform:translateX(0)}}
@keyframes ts-yon{0%,50%{transform:scaleX(1)}51%,100%{transform:scaleX(-1)}}
@keyframes ts-zipla{from{transform:translateY(0) rotate(-3deg) scale(1.03,.96)}to{transform:translateY(-13px) rotate(3deg) scale(.98,1.03)}}
@keyframes ts-golge{from{transform:scale(1);opacity:1}to{transform:scale(.7);opacity:.6}}
@keyframes ts-sut{0%,38%{transform:rotate(0) scale(1)}42%{transform:rotate(-8deg) scale(1.08,.9)}
  46%{transform:rotate(10deg) translateY(-34px) scale(.96,1.06)}50%,88%{transform:rotate(0) scale(1)}
  92%{transform:rotate(-8deg) scale(1.08,.9)}96%{transform:rotate(10deg) translateY(-34px)}100%{transform:rotate(0)}}

@media (max-width:900px){.mk-layer{display:none}}
@media (prefers-reduced-motion:reduce){.mk-layer *{animation:none!important}.mk-sp,.mk-dz-yol{display:none}}
</style>
"""

HTML = """
<div class="mk-layer" aria-hidden="true">
  <div class="mk-sp"><div class="mk-sp-ip"></div><div class="mk-sp-govde"><div class="mk-img"></div></div></div>

  <div class="mk-dz-yol"><div class="mk-dz-yon"><div class="mk-dz-dalga"><div class="mk-dz">
    <div class="g"></div><div class="l"></div><div class="r"></div></div></div></div></div>

  <div class="mk-ts-yol"><div class="mk-ts-yon"><div class="mk-golge"></div>
    <div class="mk-ts"><div class="mk-img"></div></div></div></div>

  <div class="mk-bm-yol"><div class="mk-bm-yon"><div class="mk-golge"></div>
    <div class="mk-bm"><div class="mk-img"></div></div></div></div>
</div>
"""


def maskotlari_goster(aktif: bool = True) -> None:
    """Maskotları sayfaya ekler. app.py içinde st.stop()'tan önce bir kez çağırın."""
    if not aktif:
        return
    degiskenler = ""
    for ad in ADLAR:
        uri = _gorsel_uri(ad)
        if uri:
            degiskenler += f"--img-{ad}:url({uri});"
    # Markdown boş satırı/girintiyi kod bloğu sayabilir; tüm HTML tek satıra indirilir.
    html = f"{CSS}<style>.mk-layer{{{degiskenler}}}</style>{HTML}"
    html = "".join(satir.strip() for satir in html.splitlines())
    st.markdown(html, unsafe_allow_html=True)
