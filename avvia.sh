#!/bin/sh
# Avvio su Linux: ./avvia.sh [GG-MM-AAAA] [--solo-link]
cd "$(dirname "$0")" || exit 1
exec .venv/bin/python ippica.py "$@"
