import json

try:
    with open('prepa hackaton.ipynb', 'r', encoding='utf-8') as f:
        nb = json.load(f)

    with open('models_extraction.md', 'w', encoding='utf-8') as out:
        for i, cell in enumerate(nb['cells']):
            if cell['cell_type'] == 'code':
                source = ''.join(cell.get('source', []))
                lower_source = source.lower()
                if 'joblib.dump' in lower_source or 'xgb' in lower_source or 'lightgbm' in lower_source or 'rendement' in lower_source or 'meningite' in lower_source or 'ira' in lower_source:
                    out.write(f"### CELL {i}\n```python\n{source}\n```\n\n")
except Exception as e:
    with open('models_extraction.md', 'w', encoding='utf-8') as out:
        out.write(f"Error: {e}")
