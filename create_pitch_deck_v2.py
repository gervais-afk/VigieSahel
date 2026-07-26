from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_slide(prs, title, content, image_path):
    blank_slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_slide_layout)

    import os
    left_bg_path = r"c:\Users\HP\Desktop\Projet_Hackathon\arriere plan slide coté gauche en blanc.jpg"
    if os.path.exists(left_bg_path):
        slide.shapes.add_picture(left_bg_path, Inches(0), Inches(0), width=Inches(5), height=Inches(5.625))

    # 1. Image (Right Half)
    if image_path:
        slide.shapes.add_picture(image_path, Inches(5), Inches(0), width=Inches(5), height=Inches(5.625))

    # 2. Add Title (Left Side)
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(4.2), Inches(1))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.bold = True
    p.font.size = Pt(28)
    p.font.color.rgb = RGBColor(0x2D, 0x34, 0x36)

    # 3. Add Content (Left Side below Title)
    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(2.0), Inches(4.2), Inches(3.0))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        par = tf2.add_paragraph() if i > 0 else tf2.paragraphs[0]
        if line.startswith('* '):
            line = line[2:]
            par.level = 0
        par.text = line
        par.font.size = Pt(16)
        par.font.color.rgb = RGBColor(0x63, 0x6E, 0x72) 
        par.space_after = Pt(14)

def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(5.625)

    slides_data = [
        {
            "title": "VigieSahel : L'IA qui transforme l'incertitude en résilience.",
            "content": "* Plateforme intelligente de résilience sahélienne.\n\nL'IA au service de la santé et de l'agriculture.\n\nAnticiper aujourd'hui pour protéger demain.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_1_vision_1774091221991.png"
        },
        {
            "title": "Face aux crises silencieuses du Sahel.",
            "content": "* Crise Sanitaire : Épidémies de méningite et infections respiratoires (IRA).\n\nCrise Agricole : Pertes massives de récoltes et insécurité alimentaire.\n\nLe Brouillard : Des centres de santé surchargés et des semis impossibles à planifier.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_2_probleme_v2_1774091238574.png"
        },
        {
            "title": "Une plateforme unique : Prédire, Prévenir, Protéger.",
            "content": "* Cerveau IA : Modèles Random Forest & XGBoost entraînés localement.\n\nAccessibilité : PWA mobile légère, sans store, adaptée à la faible connectivité.\n\nAction : Alertes automatiques par Email et SMS en temps réel.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_3_solution_v2_1774091258012.png"
        },
        {
            "title": "Le parcours d'Amadou à N'Djaména.",
            "content": "* 01. Inscription : Abonnement aux alertes en 30 secondes via la PWA.\n\n02. Détection IA : Pic de PM2.5 > 55 µg/m³ détecté à 48h.\n\n03. Protection : Amadou protège sa famille et ajuste son calendrier de semis.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_4_usage_1774091281798.png"
        },
        {
            "title": "Des résultats concrets pour le développement durable.",
            "content": "* Santé (ODD 3) : +3 000 personnes alertées dès la première semaine.\n\nFaim Zéro (ODD 2) : +15% de rendement agricole estimé.\n\nClimat (ODD 13) : Une technologie souveraine face aux aléas.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_5_impact_1774091301771.png"
        },
        {
            "title": "Roadmap : Vers une couverture panafricaine.",
            "content": "* Phase 1 : MVP opérationnel au Tchad et au Cameroun.\n\nPhase 2 : Partenariats avec l'OMS et la Croix-Rouge.\n\nPhase 3 : Extension WhatsApp/USSD et déploiement dans 5 pays.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_6_deploiement_1774091320322.png"
        },
        {
            "title": "VigieSahel : Investissez dans la résilience.",
            "content": "* Une architecture Cloud & Open Source scalable.\n\nRejoignez un projet à fort impact humain et technologique.\n\nContact • GitHub • Dashboard.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_7_conclusion_v2_1774091339502.png"
        }
    ]

    for d in slides_data:
        create_slide(prs, d['title'], d['content'], d['image'])

    output_path = r"c:\Users\HP\Desktop\Projet_Hackathon\Pitch_Deck_VigieSahel_V2.pptx"
    prs.save(output_path)
    print(f"Presentation V2 saved successfully to: {output_path}")

if __name__ == '__main__':
    main()
