# EXEGESE — continuidade D17

**0.1.0-d17.candidate.1** — suplemento D14–D16.

Uma falha de acesso a recurso de infraestrutura não equivale à recusa semântica da instrução. O worker D17 mantém respostas do contrato existente e preserva a tradução canônica ao retomar.

## Regras

| Regra | Decisão |
|---|---|
| unavailable | Falha de infraestrutura ou processo. Não significa que a política recusou ou que houve ausência de efeito. Envelope sem dados; cliente mapeia para ConnectionError. |
| denied | Recusa explícita da política local, PermissionError sem errno do SO. Não concede nova autoridade nem comprova o que aconteceu em tentativa anterior. |
| invalid / clarify | Comando inválido ou instrução ambígua. Não emitir ação válida por aproximação; D16 mantém diagnóstico e prévia. |
| ok | Dados correlacionados ao envelope; recibo e evidência ainda sujeitos aos validadores D15. Lookup com entry=null é diferente de indisponibilidade. |
| Infraestrutura | PermissionError com errno proveniente do SO que escapa da operação: unavailable. O cliente pode manter a tarefa pending para retomar. SQLite indisponível continua unavailable. |
| Política | PermissionError explícito sem errno: denied. Ambiguidade: clarify. Dados malformados: invalid. Nenhum dado de erro no envelope. |
| Retomada | Mesmo contrato e tarefa retornam o mesmo comando por Interpreter idempotente; nenhum comando é fabricado a partir do erro. Diagnóstico D16 contradictory_criteria chega agora corretamente ao cliente ÍMPETO, que revalida os índices. |

## Fluxo

```mermaid
flowchart TB
  a["Envelope correlacionado<br/>+ configuração local"]
  b{"Política e operação<br/>permitidas?"}
  c{"Trabalhador / recurso<br/>disponível?"}
  d["Resposta denied<br/>sem dados"]
  e["Resposta unavailable<br/>sem dados"]
  f["Traduzir / consultar journal<br/>de interpretação"]
  g["Resposta ok correlacionada<br/>ou erro de contrato"]
  a --> b
  b -->|não| d
  b -->|sim| c
  c -->|não| e
  c -->|sim| f
  f --> g
```

## Telas D14
Mesa de interpretação D14 pode apresentar indisponibilidade, recusa ou diagnóstico separadamente. Nenhuma tela implementada ou alterada.

## Limites
O worker não cria novos códigos RPC nem distingue automaticamente se a infraestrutura voltará. Recusas de catálogo/autorização continuam denied. A correção não amplia tradução, aprendizado, catálogo ou políticas. Diagnóstico D16 é informativo, não autorização.

## Código
worker.py: handle; testes/test_interpretador_d17.py; IPC de diagnóstico e dependências no ÍMPETO.

[Word com desenhos](ARQUITETURA-D17.docx) · [Maquetes e arquitetura D14](ARQUITETURA-D14.docx) · [Verificação](VERIFICACAO-D17.md)
