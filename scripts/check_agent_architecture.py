"""Read-only checks for the agent protocol. Run from any directory.

python3 scripts/check_agent_architecture.py --baseline 930e412 --expected-branch docs/es02-agent-architecture
A baseline must be available locally as a Git commit. No files are rewritten.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = ("SKILL.md", "AGENTS.md", "CLAUDE.md")
AGENTS = ("GPT", "CLAUDE")
ARCHITECTURE = (
    "AGENT_ARCHITECTURE.md", "AGENT_PROTOCOL.md",
    "HANDOFF_CONTRACT.md", "HANDOFF_ES03.md",
)
REQUIREMENT_FILES = (
    "functional.md", "non_functional.md", "anatomical.md",
    "manufacturing.md", "agent_governance.md",
)
BLENDS = (
    "blender/blockout/mascote_blockout_v01.blend",
    "blender/blockout/mascote_blockout_v02.blend",
)
FIELDS = (
    "Agente responsável", "Tarefa concluída", "Branch e commit de entrega",
    "Versão da malha", "Arquivos alterados", "Regiões modificadas",
    "Regiões protegidas", "Requisitos envolvidos", "Testes executados",
    "Evidências disponíveis", "Problemas pendentes", "Próxima tarefa recomendada",
)
TASK_FIELDS = (
    "task_id", "title", "agent", "source_branch", "source_commit",
    "requirements", "input_files", "editable_files", "protected_files",
    "editable_regions", "protected_regions", "dependencies", "expected_outputs",
    "required_tests", "required_evidence", "quality_gate", "stop_conditions",
    "handoff_target",
)
ID_PATTERN = re.compile(r"\b(?:RNF|RF|RA|RM|RG)-\d{3}\b")
LINK_PATTERN = re.compile(r"\]\(([^)]+)\)")
errors = []


def git(*args):
    result = subprocess.run(
        ["git", *args], cwd=ROOT, text=True, capture_output=True, check=False
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "git " + " ".join(args))
    return result.stdout.strip()


def fail(message):
    errors.append(message)


def read(path):
    file = ROOT / path
    if not file.is_file():
        fail(f"Arquivo ausente: {path}")
        return ""
    return file.read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", default="930e412f9e568104eaa410f046fe0151a747b464")
    parser.add_argument("--expected-branch", default=None)
    parser.add_argument("--check-requirements", action="store_true",
                        help="Require baseline requirement files to remain unchanged")
    args = parser.parse_args()

    required = list(ENTRIES)
    required += [f"agents/{a}/{n}.md" for a in AGENTS for n in
                 ("README", "HISTORY", "DECISIONS", "HANDOFF")]
    required += [f"docs/architecture/{name}" for name in ARCHITECTURE]
    required += ["docs/requirements/SRS.md",
                 "docs/requirements/acceptance_criteria.md"]
    documents = {path: read(path) for path in required}
    req_text = {name: read(f"docs/requirements/{name}") for name in REQUIREMENT_FILES}
    known = set()
    for name, content in req_text.items():
        ids = re.findall(r"^\| ((?:RNF|RF|RA|RM|RG)-\d{3}) \|", content, re.M)
        for identifier in ids:
            if identifier in known:
                fail(f"Requisito duplicado: {identifier}")
            known.add(identifier)
        if not ids:
            fail(f"Catálogo sem requisitos: {name}")

    for path, content in documents.items():
        for identifier in sorted(set(ID_PATTERN.findall(content)) - known):
            fail(f"{path}: requisito inexistente {identifier}")
        for link in LINK_PATTERN.findall(content):
            link = link.strip().split()[0].strip("<>")
            if "://" in link or link.startswith(("mailto:", "#")):
                continue
            local = unquote(link.split("#", 1)[0])
            if local and not (ROOT / path).parent.joinpath(local).exists():
                fail(f"{path}: link ausente {link}")

    contract = documents["docs/architecture/HANDOFF_CONTRACT.md"]
    yaml_block = re.search(r"```yaml\n(.*?)\n```", contract, re.S)
    if not yaml_block:
        fail("Modelo YAML ausente")
    else:
        found = re.findall(r"^([a-z_]+):", yaml_block.group(1), re.M)
        if found != list(TASK_FIELDS):
            fail("Campos do modelo de tarefa ausentes, repetidos ou fora de ordem")

    for agent in AGENTS:
        path = f"agents/{agent}/HANDOFF.md"
        content = documents[path]
        headings = re.findall(r"^## (.+)$", content, re.M)
        if headings != list(FIELDS):
            fail(f"{path}: seções obrigatórias ausentes, repetidas ou fora de ordem")
        for field in FIELDS:
            match = re.search(rf"^## {re.escape(field)}\n(.*?)(?=\n## |\Z)",
                              content, re.M | re.S)
            if not match or not match.group(1).strip():
                fail(f"{path}: seção vazia {field}")

    # Checks a small explicit set of conflicting claims, not semantic equivalence.
    all_instructions = "\n".join(documents.values()).lower()
    contradictions = (
        ("permitir sobrescrever a v1", "v1 e v2 são checkpoints"),
        ("g2 aprovado", "g2 está pendente"),
        ("aprovação estética automática", "usuário decide a aprovação estética"),
    )
    for unsafe, protective in contradictions:
        if unsafe in all_instructions and protective in all_instructions:
            fail(f"Instruções contraditórias detectadas: {unsafe}")

    for entry in ("AGENTS.md", "CLAUDE.md"):
        if "SKILL.md" not in documents[entry]:
            fail(f"{entry}: leitura de SKILL.md ausente")

    try:
        base = git("rev-parse", "--verify", args.baseline + "^{commit}")
        current = git("branch", "--show-current")
        if not current:
            fail("HEAD destacado; informar uma branch de trabalho")
        else:
            git("check-ref-format", "--branch", current)
        if args.expected_branch:
            git("check-ref-format", "--branch", args.expected_branch)
            if current != args.expected_branch:
                fail(f"Branch atual {current!r}, esperada {args.expected_branch!r}")
        git("merge-base", "--is-ancestor", base, "HEAD")
        if args.check_requirements:
            requirements = git("ls-tree", "-r", "--name-only", base, "--",
                               "docs/requirements").splitlines()
            if not requirements:
                fail("Baseline sem arquivos de requisitos")
            for path in requirements:
                file = ROOT / path
                if not file.is_file():
                    fail(f"Requisito protegido ausente: {path}")
                    continue
                expected = git("rev-parse", f"{base}:{path}")
                if git("hash-object", "--", path) != expected or git("rev-parse", f":{path}") != expected:
                    fail(f"Requisito alterado em relação ao baseline: {path}")
        for path in BLENDS:
            expected = git("rev-parse", f"{base}:{path}")
            file = ROOT / path
            if not file.is_file():
                fail(f"BLEND protegido ausente: {path}")
                continue
            working = git("hash-object", "--", path)
            staged = git("rev-parse", f":{path}")
            if expected != working or expected != staged:
                fail(f"BLEND alterado em relação ao baseline: {path}")
    except RuntimeError as exc:
        fail(f"Verificação Git incompleta: {exc}")

    if errors:
        for message in errors:
            print("FALHA:", message, file=sys.stderr)
        return 1
    print(f"OK: {len(documents)} documentos, {len(known)} IDs, dois BLENDs e branch verificados.")
    print("Contradições: somente padrões explícitos; revisão semântica humana continua necessária.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
