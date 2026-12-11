# SDD — <Projeto>

## Propósito

Especificação de design do sistema: a fonte dos requisitos para implementação, testes e revisão. As **decisões que os justificam** estão em [`docs/adr/`](../docs/adr/README.md). Em caso de conflito, pare, registre a divergência e corrija a documentação antes de seguir.

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| [01-visao-e-escopo.md](01-visao-e-escopo.md) | Problema, solução, objetivos, atores e critérios de sucesso |

## Identificadores de Requisito

| Prefixo | SPEC |
|---------|------|
| `SCOPE`, `NFR` | 01 |

## Status dos Requisitos

- `MANDATORY`: exigido; é o padrão de todo requisito sem marcação.
- `RECOMMENDED`: pode ser adiado, mas a decisão deve ser registrada.
- `FUTURE`: fora do escopo atual.

Identificadores não são renumerados. Requisito removido é marcado como obsoleto para preservar a rastreabilidade.

## Definição de Pronto

Uma mudança está pronta quando:

- atende aos requisitos associados e cita seus identificadores;
- tem teste automatizado de sucesso e de falha, ou tabela de referência quando for cálculo;
- não expõe credencial nem dado pessoal;
- atualiza o SPEC e, quando introduz ou muda uma decisão, cria ou substitui o ADR.

## Como Usar

1. Leia `CLAUDE.md` e este README.
2. Leia o SPEC da área e os ADRs relacionados.
3. Liste os requisitos que a mudança atende.
4. Implemente, teste e atualize a documentação no mesmo trabalho.
