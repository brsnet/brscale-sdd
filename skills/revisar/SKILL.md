---
name: revisar
description: Revisa a consistência entre SPECs, ADRs e código no perfil BRScale (identificadores duplicados, índices desatualizados, ADR inexistente, requisito que o código não cumpre). Use quando a pessoa pedir "revisar as specs", "os documentos estão em dia?", "conferir os ADRs", ou antes de abrir um PR que muda comportamento.
argument-hint: "[área, ou vazio para as mudanças atuais]"
---

# Revisar a documentação

Leia primeiro `${CLAUDE_PLUGIN_ROOT}/referencia/perfil.md`.

Alvo: $ARGUMENTS (vazio: as mudanças ainda não incorporadas à branch principal).

## 1. Verificação mecânica

Rode na raiz do projeto:

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/verificar.py"
```

Pastas diferentes do padrão: `--spec <pasta>` e `--adr <pasta>`.

## 2. Verificação de conteúdo

Para o alvo, compare código e documentos:

1. Comportamento que mudou sem o SPEC mudar.
2. Requisito que o código não cumpre.
3. Decisão no código que contraria um ADR vigente, ou decisão nova sem ADR.
4. Requisito sem teste que o comprove.
5. Segredo ou dado pessoal escrito em documento.

## 3. Relatar

Uma lista do mais grave ao menos grave, cada item com o documento, o arquivo do código com a linha e a correção sugerida. O que não foi possível conferir entra como "não verificado".

Não corrija nada sem a pessoa pedir.
