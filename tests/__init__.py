"""Testes automáticos (sem hardware). Rodar da raiz do projeto: python3 -m unittest"""

# Mesma proteção do main.py (M4): no Windows, com a saída redirecionada em
# cp1252, os print com `→`, `°` e emojis não podem quebrar os testes.
import console as _console
_console.make_tolerant()
