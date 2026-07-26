#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════╗
║  VigieSahel — Ultra Premium PowerPoint Generator        ║
║  L'IA au service de la résilience sanitaire et agricole ║
║  pip install python-pptx                                ║
╚══════════════════════════════════════════════════════════╝
"""

import os, shutil
from pptx import Presentation

# ════════════════════════════════════════════════════════
#  COPIE AUTOMATIQUE DES IMAGES GÉNÉRÉES PAR IA
# ════════════════════════════════════════════════════════
_BRAIN = r"C:\Users\HP\.gemini\antigravity\brain\4832b962-6ede-43da-bf7c-80f640647bf4"
_ASSETS = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(_ASSETS, exist_ok=True)

_IMG_MAP = {
    "bg_sahel_1773918371193.png":      "bg_sahel.jpg",
    "crise_sante_1773918387990.png":   "crise_sante.jpg",
    "crise_agricole_1773918402889.png":"crise_agricole.jpg",
    "agriculteur_1773918432720.png":   "agriculteur.jpg",
    "mockup_telephone_1773918448151.png": "mockup_telephone.png",
}
for src, dst in _IMG_MAP.items():
    s = os.path.join(_BRAIN, src)
    d = os.path.join(_ASSETS, dst)
    if os.path.exists(s) and not os.path.exists(d):
        shutil.copy(s, d)
        print(f"[assets] Copié : {dst}")
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ════════════════════════════════════════════════════════
#  PALETTE DE COULEURS
# ════════════════════════════════════════════════════════
BG           = RGBColor(0x06, 0x09, 0x15)
CARD         = RGBColor(0x11, 0x17, 0x2B)
CARD_MED     = RGBColor(0x18, 0x1F, 0x38)
ORANGE       = RGBColor(0xFF, 0x6B, 0x35)
GOLD         = RGBColor(0xFF, 0xB8, 0x00)
AMBER        = RGBColor(0xFF, 0x9F, 0x43)
TEAL         = RGBColor(0x00, 0xD2, 0xA8)
GREEN        = RGBColor(0x2E, 0xCC, 0x71)
BLUE         = RGBColor(0x3B, 0x82, 0xF6)
PURPLE       = RGBColor(0x8B, 0x5C, 0xF6)
RED          = RGBColor(0xEF, 0x44, 0x44)
CORAL        = RGBColor(0xFF, 0x6B, 0x6B)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
NEAR_WHITE   = RGBColor(0xF0, 0xF0, 0xF5)
GRAY_L       = RGBColor(0xA0, 0xA3, 0xB8)
GRAY_M       = RGBColor(0x6B, 0x70, 0x85)

# ════════════════════════════════════════════════════════
#  FONCTIONS UTILITAIRES
# ════════════════════════════════════════════════════════
def set_bg_color(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def _alpha(shape, transp):
    sp_el = shape._element
    srgb = sp_el.find('.//' + qn('a:srgbClr'))
    if srgb is not None:
        for old_a in srgb.findall(qn('a:alpha')):
            srgb.remove(old_a)
        a = srgb.makeelement(qn('a:alpha'), {})
        a.set('val', str(int((100 - transp) * 1000)))
        srgb.append(a)

def shp(slide, kind, l, t, w, h, color, transp=0):
    s = slide.shapes.add_shape(kind, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = color
    s.line.fill.background()
    if transp:
        _alpha(s, transp)
    return s

def bordered(slide, l, t, w, h, color, lw=1.5):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    s.fill.background()
    s.line.color.rgb = color
    s.line.width = Pt(lw)
    return s

def txt(slide, l, t, w, h, text, sz=18, clr=WHITE, bold=False, align=PP_ALIGN.LEFT, font='Calibri', anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(sz)
    p.font.color.rgb = clr
    p.font.bold = bold
    p.font.name = font
    p.alignment = align
    return tf

def mtxt(slide, l, t, w, h, lines, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ln.get('text', '')
        p.font.size = Pt(ln.get('size', 18))
        p.font.color.rgb = ln.get('color', WHITE)
        p.font.bold = ln.get('bold', False)
        p.font.name = ln.get('font', 'Calibri')
        p.alignment = ln.get('align', PP_ALIGN.LEFT)
        p.space_before = ln.get('sb', Pt(4))
        p.space_after = ln.get('sa', Pt(4))
    return tf

def inserer_image(slide, img_path, l, t, w, h):
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, l, t, w, h)
    else:
        s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
        s.fill.solid()
        s.fill.fore_color.rgb = RGBColor(40, 45, 60)
        txt(slide, l, t, w, h, f"📸 Ajouter :\n{img_path}", 10, GRAY_M, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

def bars(slide, color):
    shp(slide, MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.06), color)
    shp(slide, MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.44), Inches(13.333), Inches(0.06), color)

def header(slide, title, color, left=Inches(0.8), top=Inches(0.4)):
    shp(slide, MSO_SHAPE.OVAL, left, top + Inches(0.15), Inches(0.18), Inches(0.18), color)
    txt(slide, left + Inches(0.3), top, Inches(10), Inches(0.55), title, 28, WHITE, True, font='Calibri Light')

def snum(slide, n, total=7):
    txt(slide, Inches(12.3), Inches(7.0), Inches(1), Inches(0.4), f"{n} / {total}", 10, GRAY_M, align=PP_ALIGN.RIGHT)

# ════════════════════════════════════════════════════════
#  SLIDE 1 — PAGE DE GARDE
# ════════════════════════════════════════════════════════
def slide1(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    inserer_image(sl, "assets/bg_sahel.jpg", Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    shp(sl, MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5), BG, 60)
    bars(sl, ORANGE)
    txt(sl, Inches(1.2), Inches(1.8), Inches(10), Inches(.4), "🌍  PLATEFORME INTELLIGENTE DE RÉSILIENCE SAHÉLIENNE", 13, GRAY_L)
    txt(sl, Inches(1.2), Inches(2.4), Inches(9), Inches(1.2), "VigieSahel", 60, WHITE, True, font='Calibri Light')
    shp(sl, MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(3.55), Inches(4), Inches(.06), ORANGE)
    txt(sl, Inches(1.2), Inches(3.8), Inches(8), Inches(.8),
        "L'Intelligence Artificielle au service de la santé\net de l'agriculture en Afrique subsaharienne.", 20, NEAR_WHITE)
    pills = [("🧠 Machine Learning", ORANGE), ("📱 PWA Mobile", TEAL), ("🔔 Alertes Temps Réel", GOLD)]
    px = Inches(1.2)
    for label, c in pills:
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, px, Inches(5.1), Inches(2.8), Inches(.52), c, 80)
        bordered(sl, px, Inches(5.1), Inches(2.8), Inches(.52), c)
        txt(sl, px, Inches(5.12), Inches(2.8), Inches(.48), label, 13, WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        px += Inches(3.05)
    inserer_image(sl, "assets/mockup_telephone.png", Inches(9.6), Inches(1.9), Inches(2.7), Inches(5.1))
    snum(sl, 1)

# ════════════════════════════════════════════════════════
#  SLIDE 2 — LE PROBLÈME
# ════════════════════════════════════════════════════════
def slide2(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    bars(sl, RED)
    header(sl, "LE PROBLÈME", RED)
    txt(sl, Inches(.8), Inches(1.3), Inches(11.5), Inches(.5),
        "Les aléas climatiques au Sahel isolent les populations face à deux crises silencieuses.", 15, GRAY_L)
    CW, CH, CY = Inches(5.6), Inches(4.0), Inches(2.0)
    for i, (img, title, color, items) in enumerate([
        ("assets/crise_sante.jpg", "CRISE SANITAIRE", CORAL,
            ["▸ Hausse des Infections Respiratoires (IRA)", "▸ Épidémies de méningite liées au vent de sable", "▸ Surcharge des centre de santé ruraux"]),
        ("assets/crise_agricole.jpg", "CRISE AGRICOLE", AMBER,
            ["▸ Pertes massives de récoltes (coton, mil, ...)", "▸ Climat imprévisible empêchant les semis", "▸ Insécurité alimentaire chronique"]),
    ]):
        cx = Inches(.7) if i == 0 else Inches(6.9)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, cx, CY, CW, CH, CARD)
        inserer_image(sl, img, cx, CY, CW, Inches(1.5))
        shp(sl, MSO_SHAPE.RECTANGLE, cx, CY + Inches(1.5), CW, Inches(.05), color)
        txt(sl, cx + Inches(.25), CY + Inches(1.7), CW - Inches(.5), Inches(.4), title, 17, color, True)
        for j, item in enumerate(items):
            txt(sl, cx + Inches(.25), CY + Inches(2.3) + j * Inches(.5), CW - Inches(.5), Inches(.5), item, 12, WHITE)
    snum(sl, 2)

# ════════════════════════════════════════════════════════
#  SLIDE 3 — LA SOLUTION
# ════════════════════════════════════════════════════════
def slide3(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    bars(sl, TEAL)
    header(sl, "NOTRE SOLUTION : VIGIESAHEL", TEAL)
    txt(sl, Inches(.8), Inches(1.3), Inches(11), Inches(.5),
        "Une plateforme unique qui prédit, prévient et protège.", 15, GRAY_L)
    pilliers = [
        ("🧠", "Intelligence\nArtificielle", ORANGE, "Modèles ML (Random Forest, XGBoost) entraînés sur la météo et les données sanitaires régionales."),
        ("📱", "Application\nPWA Inclusive", TEAL, "Installable sur mobile sans store. Légère, data-friendly, conçue pour les zones à faible connectivité."),
        ("🔔", "Alertes\nTemps Réel", GOLD, "Email & SMS automatiques envoyés dès qu'un seuil critique (PM2.5, méningite) est détecté par l'IA."),
        ("☁️", "Cloud &\nOpen Source", BLUE, "Supabase, déploiement web. Architecture modulaire, facilement transférable à de nouveaux pays."),
    ]
    for i, (icon, title, color, desc) in enumerate(pilliers):
        cx = Inches(.6) + i * Inches(3.2)
        cy = Inches(2.1)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, Inches(3.0), Inches(4.8), CARD)
        shp(sl, MSO_SHAPE.RECTANGLE, cx, cy, Inches(3.0), Inches(.05), color)
        # Cercle icône
        shp(sl, MSO_SHAPE.OVAL, cx + Inches(1.1), cy + Inches(.3), Inches(.8), Inches(.8), color, 75)
        txt(sl, cx + Inches(1.12), cy + Inches(.3), Inches(.8), Inches(.8), icon, 22, WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        txt(sl, cx + Inches(.2), cy + Inches(1.3), Inches(2.6), Inches(.8), title, 16, color, True, PP_ALIGN.CENTER)
        txt(sl, cx + Inches(.2), cy + Inches(2.2), Inches(2.6), Inches(2.4), desc, 11.5, NEAR_WHITE)
    snum(sl, 3)

# ════════════════════════════════════════════════════════
#  SLIDE 4 — CAS D'USAGE
# ════════════════════════════════════════════════════════
def slide4(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    bars(sl, ORANGE)
    header(sl, "CAS D'USAGE — LE PARCOURS D'AMADOU", ORANGE)
    # Persona
    shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, Inches(.8), Inches(1.3), Inches(11.7), Inches(1.2), CARD)
    inserer_image(sl, "assets/agriculteur.jpg", Inches(1.0), Inches(1.4), Inches(1.0), Inches(1.0))
    txt(sl, Inches(2.2), Inches(1.45), Inches(5), Inches(.4), "AMADOU MAHAMAT", 18, ORANGE, True)
    txt(sl, Inches(2.2), Inches(1.85), Inches(9), Inches(.4), "Agriculteur et père de famille  •  N'Djaména, Tchad  •  Mobile Android", 13, GRAY_L)
    # 3 Étapes
    steps = [
        ('01', '📲', 'INSCRIPTION', BLUE, "S'abonne en 30 secondes aux alertes VigieSahel pour N'Djaména via la PWA mobile."),
        ('02', '⚡', 'DÉTECTION IA', RED, "Le modèle détecte un pic de PM2.5 > 55 µg/m³. Un risque IRA est signalé pour les 48h à venir."),
        ('03', '🛡️', 'PROTECTION', GREEN, "Amadou reçoit un email d'alerte. Il protège sa famille, porte un masque et décale la période de semis."),
    ]
    for i, (num, icon, title, color, desc) in enumerate(steps):
        sx, sy = Inches(.8) + i * Inches(3.95), Inches(2.9)
        sw, sh = Inches(3.7), Inches(3.9)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, sx, sy, sw, sh, CARD)
        shp(sl, MSO_SHAPE.RECTANGLE, sx, sy, sw, Inches(.05), color)
        txt(sl, sx + Inches(.2), sy + Inches(.1), Inches(2), Inches(.9), num, 52, color, True, font='Calibri Light')
        txt(sl, sx + Inches(.2), sy + Inches(1.2), sw - Inches(.4), Inches(.5), f"{icon}  {title}", 15, color, True)
        txt(sl, sx + Inches(.2), sy + Inches(1.8), sw - Inches(.4), Inches(1.9), desc, 12, NEAR_WHITE)
    snum(sl, 4)

# ════════════════════════════════════════════════════════
#  SLIDE 5 — IMPACT SOCIÉTAL
# ════════════════════════════════════════════════════════
def slide5(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    bars(sl, GREEN)
    header(sl, "IMPACT SOCIÉTAL & ÉCONOMIQUE", GREEN)
    # Métriques clés
    metrics = [
        ("🏥", "+3 000", "personnes alertées\ndès la 1ère semaine", GREEN),
        ("🌾", "+15 %", "de rendement agricole\nestimé sur la saison", GOLD),
        ("🌍", "5 pays", "potentiellement couverts\n(Tchad, Niger, Mali...)", BLUE),
    ]
    for i, (icon, val, desc, color) in enumerate(metrics):
        cx = Inches(.8) + i * Inches(4.2)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, cx, Inches(1.5), Inches(3.9), Inches(2.0), CARD)
        shp(sl, MSO_SHAPE.RECTANGLE, cx, Inches(1.5), Inches(3.9), Inches(.05), color)
        txt(sl, cx + Inches(.2), Inches(1.65), Inches(3.5), Inches(.6), f"{icon}  {val}", 28, color, True)
        txt(sl, cx + Inches(.2), Inches(2.3), Inches(3.5), Inches(.9), desc, 12, GRAY_L)
    # ODD
    txt(sl, Inches(.8), Inches(3.8), Inches(11), Inches(.4), "Alignement avec les Objectifs de Développement Durable (ODD)", 14, GRAY_L)
    odds = [("🌡️", "ODD 3", "Santé & Bien-être", GREEN), ("🌾", "ODD 2", "Faim « Zéro »", GOLD), ("🌍", "ODD 13", "Mesures climatiques", BLUE), ("📡", "ODD 17", "Partenariats", PURPLE)]
    for i, (ic, num, name, color) in enumerate(odds):
        ox = Inches(.8) + i * Inches(3.2)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, ox, Inches(4.3), Inches(3.0), Inches(2.5), CARD_MED)
        bordered(sl, ox, Inches(4.3), Inches(3.0), Inches(2.5), color, 1)
        txt(sl, ox + Inches(.15), Inches(4.45), Inches(2.7), Inches(.5), f"{ic} {num}", 18, color, True)
        txt(sl, ox + Inches(.15), Inches(5.0), Inches(2.7), Inches(.5), name, 12, NEAR_WHITE)
    snum(sl, 5)

# ════════════════════════════════════════════════════════
#  SLIDE 6 — TECHNOLOGIE
# ════════════════════════════════════════════════════════
def slide6(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    bars(sl, BLUE)
    header(sl, "ARCHITECTURE TECHNIQUE", BLUE)
    layers = [
        ("🧠 MODÈLES IA / ML", ORANGE, "Scikit-Learn (Random Forest, XGBoost)  •  Prédiction PM2.5 + Méningite + Risque Agricole"),
        ("📱 FRONTEND (PWA)", TEAL, "Streamlit + Manifest PWA  •  Déployable sur Streamlit Cloud, Render, Hugging Face Spaces"),
        ("☁️ BACKEND / DATABASE", BLUE, "Supabase (PostgreSQL)  •  Abonnements alertes  •  Historique des prédictions"),
        ("🔔 NOTIFICATIONS", GOLD, "API Resend (Email HTML)  •  Structure extensible vers WhatsApp / USSD pour les zones non couvertes"),
    ]
    for i, (title, color, desc) in enumerate(layers):
        ly = Inches(1.4) + i * Inches(1.4)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, Inches(.8), ly, Inches(11.7), Inches(1.2), CARD)
        shp(sl, MSO_SHAPE.RECTANGLE, Inches(.8), ly, Inches(.06), Inches(1.2), color)
        txt(sl, Inches(1.1), ly + Inches(.1), Inches(5), Inches(.5), title, 14, color, True)
        txt(sl, Inches(1.1), ly + Inches(.55), Inches(11), Inches(.5), desc, 12, GRAY_L)
    snum(sl, 6)

# ════════════════════════════════════════════════════════
#  SLIDE 7 — DÉPLOIEMENT / CALL TO ACTION
# ════════════════════════════════════════════════════════
def slide7(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg_color(sl, BG)
    bars(sl, ORANGE)
    header(sl, "STRATÉGIE DE DÉPLOIEMENT", ORANGE)
    phases = [
        ("Phase 1 — Maintenant", ORANGE, "MVP Opérationnel  •  Tchad & Cameroun  •  PWA + alertes Email/SMS"),
        ("Phase 2 — 6 mois", GOLD, "Partenariats ONG (Croix-Rouge, OMS)  •  Validation terrain  •  Financement"),
        ("Phase 3 — 2 ans", GREEN, "Extension USSD & WhatsApp  •  5 pays  •  Modèles IA sur-mesure par région"),
    ]
    for i, (phase, color, desc) in enumerate(phases):
        py = Inches(1.5) + i * Inches(1.4)
        shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, Inches(.8), py, Inches(11.7), Inches(1.2), CARD)
        shp(sl, MSO_SHAPE.RECTANGLE, Inches(.8), py, Inches(.06), Inches(1.2), color)
        txt(sl, Inches(1.1), py + Inches(.12), Inches(4.5), Inches(.45), phase, 14, color, True)
        txt(sl, Inches(1.1), py + Inches(.62), Inches(10.5), Inches(.45), desc, 12, GRAY_L)
    # Call to Action central
    shp(sl, MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.5), Inches(5.4), Inches(8.3), Inches(1.4), CARD_MED)
    bordered(sl, Inches(2.5), Inches(5.4), Inches(8.3), Inches(1.4), ORANGE, 1.5)
    txt(sl, Inches(2.8), Inches(5.55), Inches(7.8), Inches(.5),
        '"VigieSahel ne prédit pas seulement demain — Elle protège aujourd\'hui."', 17, ORANGE, True, PP_ALIGN.CENTER)
    txt(sl, Inches(2.8), Inches(6.1), Inches(7.8), Inches(.4),
        "Contact  •  GitHub  •  Lien Dashboard", 12, GRAY_L, align=PP_ALIGN.CENTER)
    snum(sl, 7)

# ════════════════════════════════════════════════════════
#  GÉNÉRATION FINALE
# ════════════════════════════════════════════════════════
def main():
    if not os.path.exists('assets'):
        os.makedirs('assets')

    prs = Presentation()
    prs.slide_width  = Inches(13.333)
    prs.slide_height = Inches(7.5)

    slide1(prs)
    slide2(prs)
    slide3(prs)
    slide4(prs)
    slide5(prs)
    slide6(prs)
    slide7(prs)

    out = "VigieSahel_PitchDeck.pptx"
    prs.save(out)
    print(f"\n✅  Présentation générée : {out}")
    print("📂  Ouvrez le fichier avec PowerPoint ou Google Slides pour finaliser !")

if __name__ == "__main__":
    main()
