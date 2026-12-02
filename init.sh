#!/usr/bin/env bash
# init.sh — Verifica entorno, arnés, specs y tests.
# Se corre al EMPEZAR una sesión y antes de declarar cualquier feature `done`.
# Si falla, la sesión no avanza.

set -u
cd "$(dirname "$0")"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m'

ok()   { printf "${GREEN}[OK]${NC}    %s\n" "$1"; }
warn() { printf "${YELLOW}[WARN]${NC}  %s\n" "$1"; }
fail() { printf "${RED}[FAIL]${NC}  %s\n" "$1"; }

EXIT_CODE=0

PY=""
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c 'import sys' >/dev/null 2>&1; then
    PY="$candidate"
    break
  fi
done

echo "── 1. Entorno ─────────────────────────────────────────"
if [ -z "$PY" ]; then
  fail "No se encontró Python"
  exit 1
fi
ok "Python -> $($PY --version 2>&1)"
if [ "$($PY -c 'import sys; print(int(sys.version_info >= (3, 9)))')" != "1" ]; then
  fail "Se requiere Python >= 3.9"
  exit 1
fi

echo ""
echo "── 2. Archivos base del arnés ─────────────────────────"
for f in AGENTS.md CLAUDE.md CHECKPOINTS.md feature_list.json progress/current.md \
         docs/architecture.md docs/conventions.md docs/specs.md docs/verification.md; do
  if [ -f "$f" ]; then ok "Existe $f"; else fail "Falta $f"; EXIT_CODE=1; fi
done

echo ""
echo "── 3. feature_list.json y specs ───────────────────────"
if ! $PY scripts/validar_arnes.py; then EXIT_CODE=1; fi

echo ""
echo "── 4. Tests ───────────────────────────────────────────"
if [ -d tests ]; then
  if $PY -m unittest discover -s tests -t . -v 2>&1; then
    ok "Todos los tests pasan"
  else
    fail "Hay tests rotos"
    EXIT_CODE=1
  fi
else
  warn "No existe tests/"
fi

echo ""
echo "── 5. Resumen ─────────────────────────────────────────"
if [ $EXIT_CODE -eq 0 ]; then
  ok "Entorno listo. Puedes empezar a trabajar."
else
  fail "Entorno NO está listo. Resuelve los errores antes de avanzar."
fi
exit $EXIT_CODE
