"""Lê engineering/specifications/face_details.json, a fonte dos detalhes da V6."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = 'engineering/specifications/face_details.json'
PHASES = 'ABC'


class Catalog:
    """Intensidade efetiva e parâmetros de cada detalhe, até a fase pedida."""

    def __init__(self, path=None, phase=None):
        self.doc = json.loads(Path(path or ROOT/SOURCE).read_text(encoding='utf-8'))
        self.items = {d['id']: d for d in self.doc['details']}
        self.phase = phase or os.environ.get('V06_PHASE', 'C')
        if self.phase not in PHASES:
            raise SystemExit(f'V06_PHASE precisa ser A, B ou C: {self.phase}')
        # Para medir ou experimentar sem editar o arquivo: V06_OFF=P8,P21 desliga as duas camadas.
        self.off = set(filter(None, os.environ.get('V06_OFF', '').split(',')))

    def reached(self, phase):
        return PHASES.index(phase) <= PHASES.index(self.phase)

    def t(self, key):
        """Intensidade de 0 a 1; zero se a camada estiver desligada ou for de uma fase posterior."""
        d = self.items[key]
        on = d['enabled'] and key not in self.off and self.reached(d['phase'])
        return d['intensity'] if on else 0.0

    def p(self, key):
        return self.items[key]['parameters']

    def operations(self, stage):
        """(id, intensidade, operação) das camadas ativas numa etapa: mass, face ou relief."""
        for key, d in self.items.items():
            for i, op in enumerate(d['operations']):
                kind = 'relief' if op['op'] in ('groove', 'ridge', 'dots') else op.get('stage', 'mass')
                if kind == stage and self.t(key) and self.reached(op.get('phase', d['phase'])):
                    yield f'{key}#{i}', self.t(key), op
