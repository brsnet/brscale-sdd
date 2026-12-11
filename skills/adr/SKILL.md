---
name: adr
description: Cria ou substitui um ADR (Architecture Decision Record) no perfil BRScale, com decisão em itens verificáveis, alternativas descartadas e consequências, e atualiza o índice e os SPECs afetados. Use quando a pessoa pedir "criar um ADR", "registrar essa decisão", "mudamos de X para Y", ou antes de implementar uma decisão de arquitetura.
argument-hint: "[a decisão a registrar]"
---

# Criar um ADR

Leia primeiro `${CLAUDE_PLUGIN_ROOT}/referencia/perfil.md`.

Decisão pedida: $ARGUMENTS

## 1. Precisa mesmo de um ADR?

Precisa quando a escolha é difícil de reverter, afeta mais de uma parte do sistema, contraria o óbvio ou alguém vai perguntar "por que assim?". Correção de bug e detalhe de implementação não precisam: diga isso e sugira o SPEC ou `docs/dev/`.

## 2. Contexto

1. Leia o índice `docs/adr/README.md` (sem `docs/adr/`, ofereça a skill `iniciar`; se a pessoa quiser só o ADR, crie a pasta e o índice).
2. Abra apenas os ADRs e SPECs da área afetada.
3. Procure no código o que a decisão toca.
4. Se um ADR vigente trata do mesmo assunto, avise: este novo o **substitui** ou o **complementa**?

Pergunte somente o que não der para descobrir, em geral: o motivo da escolha e as alternativas que foram de fato consideradas. Nunca invente alternativa avaliada nem motivo; se a pessoa não souber, omita a seção.

## 3. Escrever

- Número: o maior existente + 1, com três dígitos. Nunca reaproveite.
- Arquivo: `docs/adr/ADR-NNN-Titulo-Com-Hifens-Sem-Acentos.md`.
- Modelo: `${CLAUDE_PLUGIN_ROOT}/modelos/adr.md`.
- Título é a decisão ("Um banco por empresa"), não o tema ("Multiempresa").
- Status `Proposto`, até a pessoa aprovar; `Aceito` se ela já tomou a decisão.
- Tamanho: uma tela, de 20 a 40 linhas.
- Consequências incluem pelo menos um custo.

## 4. Fechar as pontas, no mesmo trabalho

1. Acrescente a linha no índice (e na lista por categoria, se houver).
2. Se substitui outro: no antigo, mude **só o Status** para `Substituído por ADR-NNN`, e ajuste o índice.
3. Atualize os requisitos afetados em `spec/` (skill `spec`), citando o ADR.
4. Rode `python "${CLAUDE_PLUGIN_ROOT}/scripts/verificar.py"`.

Termine mostrando a decisão em três linhas e o que ela custa.
