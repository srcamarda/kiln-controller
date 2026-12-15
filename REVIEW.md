# Revisões do kiln-controller

Histórico das revisões automáticas semanais. A mais recente fica no topo. Os
relatórios completos das revisões anteriores a 09/12/2026 estão em `docs/revisao-*.md`.

## Revisão 09/12/2026

**Tipo:** só resumo do plano de ações. Não houve revisão nova de código.

### Resumo

Este arquivo foi criado nesta execução. O histórico anterior está em `docs/`. A última
revisão registrada é o resumo de 27/11 (`docs/revisao-2026-11-27.md`), que só existe na
branch local `review-2026-11-27`, sem push. Os itens de código daquele plano (M4, B6, B7)
foram resolvidos no commit `94ee580` (01/12), na branch `fix/etapa5-m4-b6`. Essa branch
foi publicada no `origin`, mas **ainda não está mergeada na `main`**. O teste manual do
hardening do systemd no Pi continua sem evidência de conclusão, então, pela regra da
revisão semanal, esta execução não faz uma revisão nova.

Testes na branch `fix/etapa5-m4-b6` (`94ee580`), no Windows:

- `py -3.11 -m unittest`, com a saída redirecionada (cp1252): **299 testes, OK, 8 skipped**.
  Isso confirma M4 na prática: sem `PYTHONIOENCODING`, nenhum `UnicodeEncodeError`.
- `python -m unittest` (o `python` padrão é o 3.12): **92 erros**, todos
  `ImportError: cannot import name 'ImageChops' from 'PIL'`. O Pillow não está instalado
  no Python 3.12. É problema do ambiente, não do código. O README agora diz que os
  testes precisam do Pillow.

### Achados

Nenhum achado novo de código (não houve revisão nova).

- Observação de processo: `fix/etapa5-m4-b6` (M4 + B6) aguarda merge na `main`.
- Observação de processo: a branch local `review-2026-11-27` não foi publicada. A nota
  sobre `PYTHONIOENCODING` que ela adiciona ao README ficou obsoleta depois de `94ee580`.
- Observação de ambiente: o Python 3.12 do PC não tem Pillow (ver acima).

### Plano de ações

- [x] Mergear `fix/etapa5-m4-b6` na `main` (M4, B6 e B7 resolvidos em `94ee580`, 299 testes OK).
- [x] Decidir o destino da branch local `review-2026-11-27`: publicar só
      `docs/revisao-2026-11-27.md` ou descartá-la. A mudança no README que ela traz
      conflita com o README atual.
- [ ] Manual no Pi: atualizar, rodar `sudo sh deploy/install.sh <usuário>` e conferir
      `systemctl status`, relés, display, encoder, gravação de curva e se `systemctl stop`
      desliga os relés. Confirmar também que a unit nova (`PYTHONIOENCODING=utf-8:backslashreplace`)
      sobe normalmente. **Ao concluir, marque este item como feito aqui:** sem isso, a próxima
      execução volta a fazer só o resumo em vez de uma revisão nova.
- [x] (Opcional, ambiente) `py -3.12 -m pip install Pillow`, ou usar `py -3.11` para os testes.

### Atualização 15/12/2026

- Merge de `fix/etapa5-m4-b6`: feito no PR #7 (`25c052e`).
- Branch local `review-2026-11-27`: descartada, sem publicar (commit `c7198c8`).
- Pillow 13.0.0 instalado no Python 3.12 do PC: `python -m unittest` roda **299 testes, OK, 8 skipped**.
- Branches já mergeadas apagadas no local e no `origin`: `fix/etapa3-m3-b5`, `fix/etapa4-b1-b4`,
  `review-2026-11-13`, `review-2026-11-20`.
- **Continua pendente:** o teste manual do hardening do systemd no Pi.

### Status das ações da revisão anterior (27/11/2026 → plano de 20/11/2026)

| Item | Status | Evidência |
| --- | --- | --- |
| Mergear o PR #6 (relatório de 20/11 + nota B7) | ✅ Feito | `dfdbee1` Merge pull request #6 (01/12) |
| M4 — `print()` com caractere fora do encoding derruba o controle | ✅ Feito (fora da `main`) | `94ee580`: `console.make_tolerant()`, `PYTHONIOENCODING` na unit, `tests/test_review_1120.py` |
| B6 — estado ilegível ou de outra versão descartado sem aviso | ✅ Feito (fora da `main`) | `94ee580`: `InvalidStateError` → `_resume_failed`, testes em `tests/test_resume.py` |
| B7 — README sem instrução para os testes no Windows | ✅ Feito | Nota no PR #6, ajustada em `94ee580` (não é mais preciso configurar nada) |
| Teste manual do hardening do systemd no Pi | ⏳ Pendente | Sem registro no código nem no git log |

Lembrete que continua valendo: os limites em software não substituem um limitador de
sobretemperatura **em hardware** em série com os contatores.

## Revisões anteriores

- 27/11/2026: só resumo do plano. Não foi publicado (a branch local `review-2026-11-27` foi descartada em 15/12/2026).
- 20/11/2026: [docs/revisao-2026-11-20.md](docs/revisao-2026-11-20.md) (M4, B6, B7).
- 13/11/2026: [docs/revisao-2026-11-13.md](docs/revisao-2026-11-13.md) (M1–M3, B1–B5, todas resolvidas nas etapas 1–4).
