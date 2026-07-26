import shutil, os

brain = r"C:\Users\HP\.gemini\antigravity\brain\4832b962-6ede-43da-bf7c-80f640647bf4"
assets = r"C:\Users\HP\Desktop\Projet_Hackathon\assets"
os.makedirs(assets, exist_ok=True)

files = {
    "bg_sahel_1773918371193.png": "bg_sahel.jpg",
    "crise_sante_1773918387990.png": "crise_sante.jpg",
    "crise_agricole_1773918402889.png": "crise_agricole.jpg",
    "agriculteur_1773918432720.png": "agriculteur.jpg",
    "mockup_telephone_1773918448151.png": "mockup_telephone.png",
}

for src, dst in files.items():
    full_src = os.path.join(brain, src)
    full_dst = os.path.join(assets, dst)
    shutil.copy(full_src, full_dst)
    print(f"OK: {dst}")

print("\nToutes les images ont ete copiees dans assets/")
