import json
import traceback

try:
    with open(r'c:\Users\HP\Desktop\Projet_Hackathon\prepa hackaton.ipynb', 'r', encoding='utf-8') as f:
        nb = json.load(f)
    with open(r'c:\Users\HP\Desktop\Projet_Hackathon\models_out.txt', 'w', encoding='utf-8') as out:
        for i, cell in enumerate(nb.get('cells', [])):
            if cell.get('cell_type') == 'code':
                src = ''.join(cell.get('source', []))
                s = src.lower()
                if 'joblib' in s or 'xgb' in s or 'lightgbm' in s or 'rendement' in s or 'meningite' in s or 'ira' in s:
                    out.write(f"==== CELL {i} ====\n" + src + "\n\n")
except Exception as e:
    with open(r'c:\Users\HP\Desktop\Projet_Hackathon\models_out.txt', 'w', encoding='utf-8') as out:
        out.write(str(traceback.format_exc()))
