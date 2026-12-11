# Perfil BRScale de documentação

Regras comuns às skills `iniciar`, `adr`, `spec` e `revisar`.

## As quatro camadas

| Onde | Responde | Conteúdo |
|------|----------|----------|
| `CLAUDE.md` | O que vale para qualquer mudança? | Curto: é carregado em toda sessão. Tabela "área → documento" e regras globais. |
| `spec/` | O que o sistema deve fazer? | Requisitos verificáveis, com identificador. |
| `docs/adr/` | Por que é assim? | Uma decisão por arquivo. |
| `docs/dev/` | Como o código funciona? | Notas de implementação por área. |

Cada informação mora em um só lugar. Detalhe de uma área nunca vai para o `CLAUDE.md`.

## Regras que valem sempre

1. **Nada inventado.** Todo fato vem do código, do repositório ou da pessoa. O que não deu para confirmar é escrito como "a confirmar" ou "não verificado", nunca como pronto ou conforme.
2. **Decisão nova nasce como ADR antes do código.**
3. **SPEC e ADR são atualizados no mesmo trabalho** que muda o comportamento.
4. **Identificadores nunca são renumerados nem reaproveitados.** Requisito removido fica no lugar, marcado como obsoleto.
5. **ADR aceito não é reescrito.** Decisão que muda vira ADR novo, e o antigo é marcado `Substituído por ADR-NNN`.
6. **Conflito entre documento e código:** pare, mostre a divergência à pessoa e corrija a documentação antes de seguir.
7. **Sem segredos nem dados pessoais** em documento: nada de senha, chave, token, nome, e-mail ou telefone de cliente. Use nomes genéricos.
8. **Leia só o necessário:** o SPEC e os ADRs da área afetada.

## Estilo de escrita

- Idioma da documentação que já existe no projeto; sem documentação, o idioma da pessoa.
- Frases curtas e afirmativas. Um requisito, uma frase que dá para testar.
- Nomes concretos: arquivo, rota, tabela, permissão, comando, em `código`.
- Registre o custo da escolha, não só o ganho.
