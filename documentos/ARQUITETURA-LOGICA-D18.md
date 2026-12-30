# EXEGESE — consistência D18

**0.1.0-d18.candidate.1**. Suplemento D14–D17.

O ensino de alias explícito deve confirmar o conteúdo que efetivamente ficou persistido. Uma inserção ignorada não pode ser anunciada como novo aprendizado.

## Invariantes

| Regra | Decisão |
|---|---|
| Gate existente | Confirmação explícita, alias ainda não reconhecido pela gramática e prova correlacionada do comando ensinado. Catálogo e partição continuam obrigatórios. |
| Escrita atômica | INSERT OR IGNORE primeiro, sob transação SQLite. Ler a instrução vencedora na mesma transação; se diferente ou ausente, levantar ValueError e desfazer a operação. |
| Repetição idempotente | Mesmo alias e mesma instrução: conservar linha e prova originais; não duplicar nem substituir. Conflito com alias existente: recusar. |
| Recuperação | Após interrupção, repetir ensino exige a confirmação original e revalidação. A tradução posterior continua revalidando catálogo e comando; nenhuma ação é executada. |

## Fluxo

```mermaid
flowchart TB
  a["Ensino explicitamente confirmado<br/>+ prova validada"]
  b["INSERT OR IGNORE<br/>na transação existente"]
  c["Ler instrução vencedora<br/>na mesma transação"]
  d{"Instrução persistida = solicitada?"}
  e["Commit: manter prova original<br/>se alias já existia"]
  f["ValueError; rollback<br/>não confirmar aprendizado"]
  a --> b
  b --> c
  c --> d
  d -->|sim| e
  d -->|não| f
```

## Telas D14
Mesa de interpretação/Aprendizado D14: reportar ensino confirmado somente se a instrução corresponde à linha persistida; conflito não é aprendizado. Nenhuma tela nova.

## Limites
Teste de conflito no instante de INSERT usa trigger de teste (injeção determinística, não dois escritores reais). A prova de ensino continua validada pelas regras D15. Não autoriza alteração de aliases existentes nem aprendizado por RPC.

## Código
learning.py: LearningInterpreter.teach; testes/test_interpretador_d18.py

[Word com desenhos](ARQUITETURA-D18.docx) · [Maquetes D14](ARQUITETURA-D14.docx) · [Verificação](VERIFICACAO-D18.md)
