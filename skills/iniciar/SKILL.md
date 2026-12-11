---
name: iniciar
description: Cria a estrutura de documentação no perfil BRScale (spec/, docs/adr/, docs/dev/ e o trecho do CLAUDE.md), em projeto novo ou a partir de código existente, com ADRs retroativos. Use quando a pessoa pedir "iniciar SDD", "documentar este projeto", "criar specs e ADRs do projeto" ou quando não existirem spec/ nem docs/adr/.
argument-hint: "[descrição do projeto]"
---

# Iniciar a documentação

Leia primeiro `${CLAUDE_PLUGIN_ROOT}/referencia/perfil.md`.

Pedido da pessoa: $ARGUMENTS

## 1. Olhar antes de escrever

Verifique o que existe: `README`, `CLAUDE.md`, `spec/`, `docs/`, estrutura de código, testes, deploy. Se já houver ADRs ou specs em outro formato ou pasta, **não duplique**: pergunte se deve adotar o que existe ou migrar. Nunca sobrescreva um arquivo existente sem mostrar a mudança.

Confira o `.gitignore`: se ele ignorar `*.md`, os documentos precisam de exceção, senão não chegam ao repositório.

## 2. Escolher o caminho

**Projeto novo** (sem código): pergunte, de uma vez e só o que não souber: qual problema e para quem; o que fica fora do escopo; restrições (linguagem, banco, hospedagem, dados sensíveis).

**Projeto com código**: levante do próprio código os módulos, as decisões já em vigor, as permissões, os testes e o deploy. Pergunte só o que o código não responde.

## 3. Propor o plano

Antes de criar, mostre em uma lista curta: os SPECs (número, nome, prefixo dos requisitos) e os ADRs (número, a decisão em uma frase). Espere a confirmação.

Divisão habitual dos SPECs, ajustada ao tamanho do projeto:

- `01-visao-e-escopo` (`SCOPE`, `NFR`)
- `02-arquitetura` (`ARCH`)
- um por área do sistema (prefixo curto próprio)
- segurança e privacidade (`SEC`, `PRIV`), quando houver dado sensível
- testes e quality gates (`QUAL`, `GATE`)
- deploy e operação (`OPS`)

Projeto pequeno começa com três ou quatro arquivos. Não crie SPEC vazio.

## 4. Criar

Use os modelos em `${CLAUDE_PLUGIN_ROOT}/modelos/`:

| Arquivo | Modelo |
|---------|--------|
| `spec/README.md` | `spec-indice.md` |
| `spec/01-visao-e-escopo.md` | `spec-visao.md` |
| `spec/NN-<area>.md` | `spec.md` |
| `docs/adr/README.md` | `adr-indice.md` |
| `docs/adr/ADR-NNN-<Titulo>.md` | `adr.md` |
| trecho no `CLAUDE.md` | `claude-md.md` (acrescente, não substitua) |

Remova do resultado todo marcador `<...>` e toda seção que não se aplica.

**ADR retroativo** (decisão que já está no código): status `Aceito`, data de hoje seguida de `(registro retroativo, a partir do estado do código)`, e uma nota no índice dizendo que as alternativas descartadas são análise de trade-offs, não registro de uma avaliação que de fato ocorreu.

## 5. Conferir

Rode `python "${CLAUDE_PLUGIN_ROOT}/scripts/verificar.py"` na raiz do projeto e corrija os erros. Entregue o resumo: arquivos criados e a lista do que ficou "a confirmar".
