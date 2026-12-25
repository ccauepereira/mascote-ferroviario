"""Contorno V7.2 × V8 × referências: o compare.py da G2-13, contando as mãos como braço.

python3 scripts/sculpt_v08/compare.py <v72.pkl> <v8.pkl> <saída.json>
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'sculpt_v07'))
import project  # noqa: E402

project.OBJECTS.update({'Mão D': 'braco_D', 'Mão E': 'braco_E'})
import compare  # noqa: E402

if __name__ == '__main__':
    old, new, out = sys.argv[1:4]
    Path(out).write_text(json.dumps(compare.run(old, new), ensure_ascii=False), encoding='utf-8')
