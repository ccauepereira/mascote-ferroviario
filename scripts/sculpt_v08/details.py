"""Lê engineering/specifications/body_details.json, a fonte dos detalhes da V8."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = 'engineering/specifications/body_details.json'
PHASES = 'ABCD'
RELIEF = ('groove', 'ridge')


class Catalog:
    """Intensidade efetiva e parâmetros de cada detalhe, até a fase pedida."""

    def __init__(self, path=None, phase=None):
        self.doc = json.loads(Path(path or os.environ.get('V08_DETAILS') or ROOT/SOURCE).read_text(encoding='utf-8'))
        self.items = {d['id']: d for d in self.doc['details']}
        self.phase = phase or os.environ.get('V08_PHASE', 'D')
        if self.phase not in PHASES:
            raise SystemExit(f'V08_PHASE precisa ser A, B, C ou D: {self.phase}')
        # Para medir ou experimentar sem editar o arquivo: V08_OFF=B1,B4 desliga as duas camadas.
        self.off = set(filter(None, os.environ.get('V08_OFF', '').split(',')))

    def reached(self, phase):
        return PHASES.index(phase) <= PHASES.index(self.phase)

    def t(self, key):
        """Intensidade de 0 a 1; zero se o detalhe estiver desligado ou for de uma fase posterior."""
        d = self.items[key]
        return d['intensity'] if d['enabled'] and key not in self.off and self.reached(d['phase']) else 0.0

    def p(self, key):
        return self.items[key]['parameters']

    def operations(self, piece, relief):
        """(id, intensidade, operação) ativas de uma peça: relevos (depois da malha) ou massas (no campo)."""
        for key, d in self.items.items():
            t = self.t(key)
            for op in d['operations'] if t else ():
                if op['piece'] == piece and (op['op'] in RELIEF) == relief:
                    yield key, t, op
