# Architecture Decision Records (ADRs)

Decisões arquiteturais do <projeto>. Cada ADR registra o contexto, a decisão e as consequências. Os requisitos que implementam as decisões estão em [`spec/`](../../spec/README.md).

## Índice

| ID | Título | Área | Status |
|----|--------|------|--------|

## Formato

Cada ADR segue esta estrutura:
- **Status**: Proposto, Aceito, Substituído ou Obsoleto.
- **Data** e **Decisores**.
- **Contexto**: o problema tratado.
- **Decisão**: a solução escolhida, em itens verificáveis.
- **Alternativas descartadas** (quando aplicável).
- **Consequências**: ganhos, custos e pendências.

## Como mudar uma decisão

1. Crie um novo ADR com o próximo número e marque o anterior como **Substituído por ADR-NNN**; nunca apague nem renumere.
2. Atualize os requisitos afetados em `spec/` no mesmo trabalho e preserve os identificadores existentes.
