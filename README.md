# brscale-sdd

Plugin do Claude Code para escrever **SPECs** e **ADRs** no método usado na BRScale: requisitos com identificador, decisões registradas antes do código e documentação atualizada no mesmo trabalho.

*Claude Code plugin for spec-driven development with numbered requirements and Architecture Decision Records. Skills are written in Portuguese; documents are generated in your project's language.*

## Instalar

No Claude Code:

```
/plugin marketplace add brsnet/brscale-sdd
/plugin install brscale-sdd@brscale
```

## Usar

| Comando | O que faz |
|---------|-----------|
| `/brscale-sdd:iniciar` | Cria `spec/`, `docs/adr/` e o trecho do `CLAUDE.md`, em projeto novo ou a partir do código existente |
| `/brscale-sdd:spec <funcionalidade>` | Cria ou atualiza uma especificação |
| `/brscale-sdd:adr <decisão>` | Registra uma decisão, ou substitui uma anterior |
| `/brscale-sdd:revisar` | Confere documentos contra o código |

Também funciona em linguagem natural: "registra essa decisão como ADR", "especifica o login".

## O método

```
CLAUDE.md    o que vale para qualquer mudança (curto)
spec/        o que o sistema deve fazer
docs/adr/    por que é assim
docs/dev/    como o código funciona
```

Um requisito é uma frase que dá para testar:

```markdown
- `CAP-003` — A criação e a atribuição rodam sob trava e com chave de idempotência; reenvio não duplica.
```

As regras que sustentam o resto:

1. Nada inventado: o que não foi confirmado é "não verificado".
2. Decisão nova vira ADR **antes** do código.
3. Identificador nunca é renumerado; requisito removido vira obsoleto.
4. ADR aceito não é reescrito; é substituído por outro.
5. SPEC e ADR mudam no mesmo trabalho que o código.
6. Documento não tem segredo nem dado pessoal.

O texto completo está em [`referencia/perfil.md`](referencia/perfil.md).

## Verificador

Roda sem o Claude, só com Python 3.8+, e serve para CI:

```
python scripts/verificar.py --raiz /caminho/do/projeto
```

Acusa requisito duplicado, ADR citado que não existe, arquivo fora do índice, seção obrigatória faltando e status desconhecido.

## Desenvolver

```
claude --plugin-dir .
claude plugin validate .
```

## Licença

MIT
