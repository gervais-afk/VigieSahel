from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_slide(prs, title, content, image_path):
    blank_slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_slide_layout)

    # 1. Image (Right Half)
    if image_path:
        # slide width = 10 inches, height = 5.625 inches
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
            "title": "VigieSahel : Maîtriser l'Incertitude, Sauver l'Avenir.",
            "content": "* L'IA prédictive au service du Sahel.\n\nAgriculture • Santé • Climat.\n\nTransformer les données en décisions vitales.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_1_accroche_1774089627799.png"
        },
        {
            "title": "Un Horizon dans le Brouillard.",
            "content": "* Pertes Agricoles : Cycles de coton et cultures critiques imprévisibles.\n\nUrgence Sanitaire : Pics de PM2.5 et épidémies de méningite non anticipés.\n\nLe Coût : Des vies perdues et une économie déstabilisée par manque de données.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_2_probleme_1774089644717.png"
        },
        {
            "title": "VigieSahel : L'Oeil de l'IA sur le Sahel.",
            "content": "* Plateforme unique de prédiction croisée.\n\nFusion des données climatiques, agronomiques et sanitaires.\n\nPassage d'une gestion réactive à une stratégie proactive.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_3_solution_1774089665076.png"
        },
        {
            "title": "Trois Piliers, Un Seul Dashboard.",
            "content": "* Agri-IA : Optimisation des semis et sécurisation des revenus.\n\nSanté-Air : Alerte précoce sur les pics de pollution et risques épidémiques.\n\nDécisionnel : Interface intuitive pour décideurs non-techniques.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_4_fonctionnalites_1774089684785.png"
        },
        {
            "title": "Pourquoi VigieSahel ? L'Approche Tout-en-Un.",
            "content": "* Fin des silos : Le seul outil corrélant climat, santé et agriculture.\n\nExpertise Locale : Algorithmes entraînés sur les spécificités du Sahel.\n\nRéactivité Totale : Une vision 360° pour une action immédiate.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_5_avantage_1774089701540.png"
        },
        {
            "title": "Un Impact Global, Des Acteurs Clés.",
            "content": "* Gouvernements & ONG : Ministères et agences humanitaires.\n\nCoopératives : Syndicats de coton et grands producteurs.\n\nFinance : Assureurs agricoles et banques de développement.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_6_cibles_1774089719208.png"
        },
        {
            "title": "Bâtissons la Résilience Sahélienne.",
            "content": "* Investissez dans la sécurité de demain.\n\nContactez-nous pour une démo en direct.\n\nVigieSahel : Prédire pour Protéger.",
            "image": r"C:\Users\HP\.gemini\antigravity\brain\572f1848-ea14-4ca6-a8b9-1a63a9966ac5\slide_7_conclusion_1774089735293.png"
        }
    ]

    for d in slides_data:
        create_slide(prs, d['title'], d['content'], d['image'])

    output_path = r"c:\Users\HP\Desktop\Projet_Hackathon\Pitch_Deck_VigieSahel.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == '__main__':
    main()
