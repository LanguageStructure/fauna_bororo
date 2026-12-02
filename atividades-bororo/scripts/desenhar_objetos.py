"""Desenha as ilustrações dos objetos (img/objetos/*.svg) no estilo das atividades do Alfabeto Terena:
papel creme, contorno marrom, aquarela (filtro de ondulação), luz e sombra suaves, 1200 x 900.

Desenhos de objetos do dia a dia Bororo atestados no dicionário e na Enciclopédia Bororo do Boe Eno Moto,
sem pinturas de clã nem distintivos de penas. Do Alfabeto Terena vem só a técnica de desenho
(papel, aquarela, contorno); nenhum objeto, padrão ou cor Terena é usado
(ver CULTURA.md do boeenomoto). São provisórios até haver desenhos ou fotos feitos nas aldeias.

    python3 scripts/desenhar_objetos.py
"""
import math
import pathlib
import random

SAIDA = pathlib.Path(__file__).resolve().parent.parent / "img" / "objetos"

DEFS = """<defs>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 .55  0 0 0 0 .45  0 0 0 0 .35  0 0 0 .06 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="wc" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/><feGaussianBlur stdDeviation=".5"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="2" seed="11" result="t"/><feColorMatrix in="t" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -.9 .55" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
<radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#fdf8ee"/><stop offset="1" stop-color="#f6ead6"/></radialGradient>
<linearGradient id="madeira" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8935a"/><stop offset=".45" stop-color="#a8743f"/><stop offset="1" stop-color="#7a4f2a"/></linearGradient>
<linearGradient id="madeiraH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a4f2a"/><stop offset=".4" stop-color="#b9824a"/><stop offset="1" stop-color="#8a5a30"/></linearGradient>
<linearGradient id="taquara" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efd9a0"/><stop offset=".5" stop-color="#d9b56e"/><stop offset="1" stop-color="#b48d4a"/></linearGradient>
<radialGradient id="barro" cx="38%" cy="35%" r="75%"><stop offset="0" stop-color="#7b5a45"/><stop offset=".55" stop-color="#4a3426"/><stop offset="1" stop-color="#2a1d15"/></radialGradient>
<linearGradient id="ferro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e5e8"/><stop offset=".5" stop-color="#a7adb4"/><stop offset="1" stop-color="#6d737b"/></linearGradient>
<pattern id="trama" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#dcbb7c"/><path d="M0 0h12v6H0zM12 12h12v6H12z" fill="#c69e5c"/><path d="M0 6h12v6H0zM12 18h12v6H12z" fill="#e8cc92"/><path d="M12 0v24M0 12h24" stroke="#a87d43" stroke-width="1.2"/></pattern>
<pattern id="lisa" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#e0c389"/><path d="M0 7h14M7 0v14" stroke="#c4a064" stroke-width="1.4"/></pattern>
<pattern id="trama2" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#e3c588"/><path d="M0 0h9v9H0zM9 9h9v9H9z" fill="#caa261"/><path d="M0 9h18M9 0v18" stroke="#a87d43" stroke-width="1"/></pattern>
</defs>"""

TRACO = 'stroke="#5a4030" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


def svg(corpo, sombra=(600, 720, 360, 34)):
    cx, cy, rx, ry = sombra
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" width="1200" height="900">{DEFS}'
            f'<rect width="1200" height="900" fill="url(#bg)"/><rect width="1200" height="900" filter="url(#paper)" fill="#fff"/>'
            f'<g transform="translate(600 470) scale(1.15) translate(-600 -470)">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#8a6a4a" opacity=".16" filter="url(#soft)"/>'
            f'<g filter="url(#wc)" {TRACO}>{corpo}</g></g>'
            f'<rect width="1200" height="900" fill="#fff" opacity=".07" filter="url(#grain)"/></svg>')


def amarracao(x, y, w, h, voltas=6, ang=0, cor="#f3ede0"):
    """Amarração de linha de algodão em volta de uma peça."""
    s = f'<g transform="rotate({ang} {x} {y})">'
    s += f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="6" fill="{cor}"/>'
    for i in range(voltas):
        xx = x - w / 2 + (i + .5) * w / voltas
        s += f'<path d="M{xx - 4} {y - h / 2} L{xx + 4} {y + h / 2}" stroke="#b9ad97" stroke-width="2" fill="none"/>'
    return s + "</g>"


D = {}

# baiga/boeiga — arco liso, sem enfeites (os enfeites de arco são de clã)
D["baiga"] = svg(
    '<path d="M180 640 Q600 130 1020 640" fill="none" stroke="#5a4030" stroke-width="34"/>'
    '<path d="M180 640 Q600 130 1020 640" fill="none" stroke="url(#madeira)" stroke-width="28" stroke-linecap="round"/>'
    '<path d="M200 615 Q600 160 1000 615" fill="none" stroke="#d9a76a" stroke-width="5" opacity=".7"/>'
    '<line x1="186" y1="640" x2="1014" y2="640" stroke="#6b5a48" stroke-width="3"/>'
    +
    '<path d="M168 650 q12 -22 26 -8" fill="#5a4030"/><path d="M1032 650 q-12 -22 -26 -8" fill="#5a4030"/>',
    sombra=(600, 690, 430, 26))

# flecha — haste de taquara com nós, ponta de madeira, penas lisas amarradas com linha
def flecha(dy, ang):
    nos = "".join(f'<rect x="{x}" y="-9" width="6" height="18" rx="2" fill="#b48d4a"/>' for x in (330, 560, 790))
    return (f'<g transform="translate(600 {450 + dy}) rotate({ang}) translate(-600 0)">'
            '<rect x="140" y="-9" width="840" height="18" rx="9" fill="url(#taquara)"/>' + nos +
            '<path d="M960 -11 L1110 0 L960 11 Z" fill="url(#madeiraH)"/>'
            '<path d="M150 -10 Q230 -70 330 -12 Z" fill="#d8d2c4"/><path d="M150 10 Q230 70 330 12 Z" fill="#c9c1b0"/>'
            '<path d="M170 -18 L320 -14 M170 18 L320 14" stroke="#9d9484" stroke-width="2"/>'
            + amarracao(345, 0, 34, 22, 4) + amarracao(945, 0, 34, 22, 4) + "</g>")
D["tugo"] = svg(flecha(-40, -14) + flecha(70, -8), sombra=(600, 700, 420, 26))

# kodorabo — cesto redondo de broto de babaçu (dicionário Boe Eno Moto)
D["kodorabo"] = svg(
    '<path d="M330 330 Q290 610 420 710 Q600 790 780 710 Q910 610 870 330 Z" fill="url(#trama)"/>'
    '<path d="M330 330 Q290 610 420 710 Q600 790 780 710 Q910 610 870 330 Z" fill="url(#sombraCesto)" stroke="none"/>'
    '<defs><linearGradient id="sombraCesto" x1="0" x2="1"><stop offset="0" stop-color="#5a3a1a" stop-opacity=".28"/><stop offset=".45" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#5a3a1a" stop-opacity=".35"/></linearGradient></defs>'
    + "".join(f'<path d="M{350 + i * 4} {400 + i * 60} Q600 {425 + i * 66} {850 - i * 4} {400 + i * 60}" fill="none" stroke="#a87d43" stroke-width="3"/>' for i in range(5)) +
    '<ellipse cx="600" cy="330" rx="272" ry="52" fill="#7a5530"/>'
    '<ellipse cx="600" cy="330" rx="250" ry="38" fill="#4a3220"/>'
    '<path d="M328 330 Q600 400 872 330" fill="none" stroke="#c9a062" stroke-width="16"/>'
    '<path d="M335 322 Q600 260 865 322" fill="none" stroke="#d6ad6c" stroke-width="10"/>',
    sombra=(600, 740, 290, 34))

# beto — esteira lisa de broto de buriti, sem desenhos, enrolada pela metade
D["beto"] = svg(
    '<path d="M250 560 L870 560 L1010 700 L390 700 Z" fill="url(#lisa)"/>'
    '<path d="M250 560 L870 560 L1010 700 L390 700 Z" fill="#7a5530" opacity=".12" stroke="none"/>'
    + "".join(f'<line x1="{390 + i * 31}" y1="700" x2="{390 + i * 31 - 6}" y2="726" stroke="#b48d4a" stroke-width="3"/>' for i in range(21)) +
    '<rect x="250" y="370" width="620" height="190" rx="95" fill="url(#lisa)"/>'
    '<rect x="250" y="370" width="620" height="190" rx="95" fill="url(#rolo)" stroke="none"/>'
    '<defs><linearGradient id="rolo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5a3a1a" stop-opacity=".35"/></linearGradient></defs>'
    '<ellipse cx="870" cy="465" rx="56" ry="95" fill="#d9b77a"/>'
    '<path d="M870 400 a40 64 0 1 0 1 0 M870 425 a24 40 0 1 0 1 0 M870 448 a10 17 0 1 0 1 0" fill="none" stroke="#a87d43" stroke-width="4"/>',
    sombra=(620, 715, 400, 26))

# panela grande de barro (aria), escura e polida
D["aria"] = svg(
    '<path d="M300 420 Q260 700 600 730 Q940 700 900 420 Z" fill="url(#barro)"/>'
    '<ellipse cx="600" cy="420" rx="305" ry="62" fill="#3a281d"/>'
    '<ellipse cx="600" cy="420" rx="270" ry="44" fill="#1d140e"/>'
    '<path d="M300 420 Q600 500 900 420" fill="none" stroke="#6e5040" stroke-width="10"/>'
    '<path d="M370 500 Q400 640 520 690" fill="none" stroke="#c4a58d" stroke-width="14" opacity=".35"/>'
    '<path d="M330 560 Q600 640 870 560" fill="none" stroke="#2a1d15" stroke-width="3" opacity=".6"/>',
    sombra=(600, 730, 320, 30))

# pote de barro (pori), com gargalo
D["pori"] = svg(
    '<path d="M530 230 L670 230 L660 320 Q860 390 840 560 Q820 740 600 750 Q380 740 360 560 Q340 390 540 320 Z" fill="url(#barro)"/>'
    '<ellipse cx="600" cy="230" rx="88" ry="22" fill="#3a281d"/><ellipse cx="600" cy="230" rx="64" ry="13" fill="#1d140e"/>'
    '<path d="M540 320 Q600 345 660 320" fill="none" stroke="#2a1d15" stroke-width="4"/>'
    '<path d="M430 430 Q400 560 470 680" fill="none" stroke="#c4a58d" stroke-width="16" opacity=".33"/>'
    '<path d="M370 520 Q600 590 830 520" fill="none" stroke="#2a1d15" stroke-width="3" opacity=".55"/>',
    sombra=(600, 750, 250, 28))



# puduga — pente (Enciclopédia Bororo, Aga): desenho genérico de lascas amarradas
dentes = "".join(
    f'<path d="M{340 + i * 30} 400 L{336 + i * 30 + random.Random(i).randint(-4, 4)} {650 + random.Random(i + 50).randint(-14, 14)}" stroke="#7a4f2a" stroke-width="16"/>'
    f'<path d="M{340 + i * 30} 400 L{336 + i * 30} 640" stroke="#c8935a" stroke-width="9"/>'
    for i in range(18))
D["puduga"] = svg(
    '<g transform="rotate(-8 600 500)">' + dentes +
    '<rect x="310" y="300" width="580" height="44" rx="14" fill="url(#madeira)"/>'
    '<rect x="310" y="360" width="580" height="44" rx="14" fill="url(#madeira)"/>'
    + amarracao(600, 352, 520, 30, 40) + '</g>',
    sombra=(600, 700, 330, 28))

# buke — rede de pescar de fibra de tucum, pendurada numa vara
malha = []
for i in range(14):
    x = 300 + i * 46
    malha.append(f'<path d="M{x} 260 Q{x + 23 + (i - 7) * 4} 480 {x + (i - 7) * 18} 700" fill="none" stroke="#6b5a48" stroke-width="2.5"/>')
for j in range(9):
    y = 300 + j * 46
    larg = 330 + j * 22
    malha.append(f'<path d="M{600 - larg} {y} Q600 {y + 26} {600 + larg} {y}" fill="none" stroke="#6b5a48" stroke-width="2.5"/>')
D["buke"] = svg(
    '<rect x="200" y="240" width="800" height="26" rx="13" fill="url(#madeira)"/>'
    '<path d="M280 262 L240 700 Q600 760 960 700 L920 262 Z" fill="#efe6d2" opacity=".35" stroke="none"/>'
    + "".join(malha) +
    '',
    sombra=(600, 745, 360, 22))



# micira — peneira de nervuras de folíolos de palmeira (Enciclopédia Bororo, Boe eke)
D["micira"] = svg(
    '<ellipse cx="600" cy="520" rx="360" ry="170" fill="#7a4f2a"/>'
    '<ellipse cx="600" cy="505" rx="335" ry="150" fill="url(#trama2)"/>'
    '<ellipse cx="600" cy="505" rx="335" ry="150" fill="url(#fundoPen)" stroke="none"/>'
    '<defs><radialGradient id="fundoPen" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#5a3a1a" stop-opacity=".35"/></radialGradient></defs>'
    '<ellipse cx="600" cy="505" rx="350" ry="160" fill="none" stroke="url(#madeira)" stroke-width="24"/>'
    '<path d="M260 520 Q600 720 940 520" fill="none" stroke="#6b4423" stroke-width="10"/>',
    sombra=(600, 700, 380, 30))

# kaibori — mão de pilão, dentro do kaia, pilão de madeira (Boe eke)
D["kaibori"] = svg(
    '<path d="M640 470 L760 130" stroke="#5a4030" stroke-width="64"/>'
    '<path d="M640 470 L760 130" stroke="url(#madeiraH)" stroke-width="56" stroke-linecap="round"/>'
    '<path d="M694 300 L716 238" stroke="#7a4f2a" stroke-width="44"/>'
    '<path d="M652 440 L762 140" stroke="#dcae74" stroke-width="6" opacity=".6"/>'
    '<path d="M400 470 L800 470 L760 640 L800 740 L400 740 L440 640 Z" fill="url(#madeiraH)"/>'
    '<ellipse cx="600" cy="470" rx="200" ry="44" fill="#c8935a"/><ellipse cx="600" cy="472" rx="150" ry="30" fill="#4a3220"/>'
    '<path d="M440 640 L760 640" stroke="#6b4423" stroke-width="3"/>'
    '<path d="M470 520 L470 620 M520 690 L520 735 M700 500 L700 610" stroke="#6b4423" stroke-width="2"/>',
    sombra=(600, 745, 260, 28))

# baku — bandeja trançada de broto de palmeira, também usada como abano (Boe eke)
D["baku"] = svg(
    '<g transform="rotate(-10 600 470)">'
    '<rect x="560" y="560" width="80" height="170" rx="20" fill="url(#taquara)"/>'
    + amarracao(600, 600, 86, 40, 6, cor="#e6cf9c") +
    '<path d="M600 600 Q330 560 340 360 Q360 200 600 190 Q840 200 860 360 Q870 560 600 600 Z" fill="url(#lisa)"/>'
    '<path d="M600 600 Q330 560 340 360 Q360 200 600 190 Q840 200 860 360 Q870 560 600 600 Z" fill="url(#luzBaku)" stroke="none"/>'
    '<defs><radialGradient id="luzBaku" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#5a3a1a" stop-opacity=".3"/></radialGradient></defs>'
    '<path d="M600 600 Q330 560 340 360 Q360 200 600 190 Q840 200 860 360 Q870 560 600 600 Z" fill="none" stroke="#a87d43" stroke-width="14"/>'
    + "".join(f'<path d="M600 590 L{600 + 230 * math.sin(a)} {390 - 190 * math.cos(a)}" stroke="#c4a064" stroke-width="3" fill="none"/>' for a in [x / 10 for x in range(-12, 13, 3)]) +
    '</g>',
    sombra=(600, 740, 300, 28))

# kuiara — espátula de madeira para mexer a comida na panela (Boe eke)
D["kuiara"] = svg(
    '<g transform="rotate(-28 600 450)">'
    '<rect x="170" y="428" width="560" height="44" rx="22" fill="url(#madeira)"/>'
    '<path d="M720 420 Q760 380 1000 395 Q1050 450 1000 505 Q760 520 720 480 Z" fill="url(#madeira)"/>'
    '<path d="M200 440 Q450 432 720 440" fill="none" stroke="#dcae74" stroke-width="6" opacity=".7"/>'
    '<path d="M760 412 Q880 398 990 408" fill="none" stroke="#dcae74" stroke-width="6" opacity=".6"/>'
    '<path d="M740 470 Q860 480 1010 470" fill="none" stroke="#7a4f2a" stroke-width="3"/></g>',
    sombra=(600, 660, 420, 26))

if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in D.items():
        (SAIDA / f"{nome}.svg").write_text(conteudo, encoding="utf-8")
    print(len(D), "desenhos em", SAIDA)
