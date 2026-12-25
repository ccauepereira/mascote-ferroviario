#!/bin/bash
# Roda o G3 em partes independentes, duas ou três por vez, cada Blender com limite de memória (o computador tem 8 GB).
#   scripts/g3/run.sh construir | conferir | sabotar | gravar        G3_CACHE escolhe a pasta de trabalho (fora do git)
set -u
cd "$(dirname "$0")/../.."
export G3_CACHE=${G3_CACHE:-$PWD/cache/g3}
mkdir -p "$G3_CACHE/log"
status=0

capped() {  # capped <memória> <script> [args]
  local mem=$1 script=$PWD/$2; shift 2
  systemd-run --user --quiet --collect --wait --pipe -p MemoryMax="$mem" -p MemorySwapMax=0 -p OOMScoreAdjust=900 --working-directory="$PWD" \
    --setenv=PATH="$PATH" --setenv=G3_CACHE="$G3_CACHE" --setenv=G3_SO="${G3_SO:-}" --setenv=G3_PECAS="${G3_PECAS:-$G3_CACHE/pecas}" \
    --setenv=G3_CHECKS="${G3_CHECKS:-$G3_CACHE/checks}" blender -b --factory-startup --python-exit-code 1 -P "$script" "$@" 2>&1 | grep -v '^WARN\|^Read\|^Info\|^Blender\|^$'
  return "${PIPESTATUS[0]}"
}

together() {  # together <script> <etapa:arg> ...   todas ao mesmo tempo
  local script=$1 w pids=(); shift
  for w in "$@"; do capped 2G "scripts/g3/$script.py" -- ${w/:/ } > "$G3_CACHE/log/${script}_${w/:/_}.log" 2>&1 & pids+=($!); done
  for w in "${pids[@]}"; do wait "$w" || status=1; done
  for w in "$@"; do echo "== $script $w"; cat "$G3_CACHE/log/${script}_${w/:/_}.log"; done
}

case ${1:-} in
construir)
  python3 scripts/g3/joints.py > /dev/null || exit 1
  together build malhas
  together build escudo
  together build tronco short
  together build membro_D membro_E
  together build faixas vermelha punhos
  together build peito plaquinha pinos
  together build garganta arcada_sup arcada_inf
  together build olhos pe_D pe_E
  together build cabeca
  together coupons todos & together plinth tudo; wait ;;
conferir)
  together checks pecas montagem interferencia:centro
  together checks interferencia:D interferencia:E estabilidade
  together checks aparencia:cabeca aparencia:tronco_D
  together checks aparencia:tronco_E aparencia:pernas_D
  together checks aparencia:pernas_E expressao
  together checks encaixe:arcada_superior encaixe:arcada_inferior encaixe:lingua
  together checks encaixe:olho_D encaixe:olho_E escudo ;;
sabotar)
  capped 1500M scripts/g3/sabotage.py || exit 1
  python3 scripts/g3/sabotage_check.py; exit $? ;;
gravar)
  together build stl juntar ;;
*) sed -n 2,3p "$0"; exit 2 ;;
esac
exit $status
