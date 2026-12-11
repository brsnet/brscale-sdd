---
name: spec
description: Cria ou atualiza uma especificação (SPEC) no perfil BRScale, com requisitos identificados (PREFIXO-NNN), seção Como Usar e critérios de aceite. Use quando a pessoa pedir "criar uma spec", "especificar essa funcionalidade", "atualizar os requisitos", "documentar o comportamento", ou depois de mudar o comportamento de uma área já especificada.
argument-hint: "[funcionalidade ou área]"
---

# Criar ou atualizar um SPEC

Leia primeiro `${CLAUDE_PLUGIN_ROOT}/referencia/perfil.md`.

Pedido: $ARGUMENTS

## 1. Localizar

Leia `spec/README.md`. Se a área já tem SPEC, **atualize-o**; só crie arquivo novo para área nova. Sem `spec/`, ofereça a skill `iniciar`.

## 2. Entender

Leia o SPEC da área, os ADRs que ele cita e o código correspondente. Para funcionalidade nova, pergunte só o que muda o requisito: quem pode, o que acontece quando falha, o que fica de fora.

Se a funcionalidade exige uma decisão ainda não registrada, crie o ADR antes (skill `adr`).

## 3. Escrever os requisitos

Formato, um por linha:

```
- `PREFIXO-001` — Uma regra verificável, no presente.
```

- Cada requisito dá para provar com um teste. "O sistema é rápido" não é requisito; "A busca responde em até 2 s com 10 mil registros" é.
- Uma regra por identificador.
- Numere a partir do **maior número já usado** no prefixo, mesmo que o novo item entre no meio do arquivo.
- Alterou uma regra: edite o texto e mantenha o identificador. Removeu: `` `PREFIXO-007` — Obsoleto (substituído por `PREFIXO-012`). ``
- Sem marcação é obrigatório; use `RECOMMENDED` ou `FUTURE` quando não for.
- Cubra permissão, falha, dado ausente e privacidade, quando se aplicarem.

## 4. Completar

- Arquivo novo: `spec/NN-nome.md` pelo modelo `${CLAUDE_PLUGIN_ROOT}/modelos/spec.md`; registre o arquivo e o prefixo em `spec/README.md`.
- `## Como Usar`: obrigatória quando alguém opera a funcionalidade. Escreva para o usuário, sem jargão de código.
- `## Aceite`: resultados observáveis, com ao menos um caso de falha.
- Se o projeto tem matriz de rastreabilidade ou gate de testes, atualize-os.

## 5. Conferir

Rode `python "${CLAUDE_PLUGIN_ROOT}/scripts/verificar.py"`. No resumo, cite os identificadores criados, alterados e obsoletados, e o que ainda não está implementado ou testado.
