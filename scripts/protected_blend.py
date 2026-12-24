"""Recusa gravar sobre os .blend listados em modeling_constraints.json."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONSTRAINTS = 'engineering/specifications/modeling_constraints.json'


def git_blob(path):
    data = Path(path).read_bytes()
    return hashlib.sha1(b'blob %d\0' % len(data)+data).hexdigest()


def safe_output(value, root=ROOT):
    """Devolve o destino absoluto, ou encerra se ele for vazio, inválido ou protegido.

    Compara o caminho resolvido (inclui links) e, se o destino já existir, o conteúdo.
    """
    root = Path(root).resolve()
    if not value:
        raise SystemExit('Destino não informado: defina a variável de ambiente com um caminho .blend.')
    out = Path(value).expanduser()
    out = (out if out.is_absolute() else root/out).resolve()
    if out.suffix != '.blend':
        raise SystemExit(f'O destino precisa terminar em .blend: {out}')
    items = json.loads((root/CONSTRAINTS).read_text(encoding='utf-8'))['protected_files']
    for item in items:
        path = (root/item['path']).resolve()
        same = out == path or (out.exists() and path.exists() and out.samefile(path))
        if same or (out.is_file() and git_blob(out) == item['git_blob']):
            raise SystemExit(f'Recusado: {out} é um BLEND protegido ({item["path"]}).')
    return out
