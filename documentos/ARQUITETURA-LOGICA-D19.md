# EXEGESE — coerência de prova D19

**0.1.0-d19.candidate.1**. Suplemento D14–D18.

Uma prova com fim anterior ao início não deve alimentar memória, referência ou comparação de conteúdo. A D19 converte as checagens de referência e fingerprint em consumidores da mesma validação de prova usada pelo ensino.

## Invariantes

| Regra | Decisão |
|---|---|
| Cronologia | Início ≤ fim em instantes com fuso; frações decimais além dos microssegundos comparadas sem arredondar. Horários iguais são válidos. |
| Prova positiva | Identidade, digest, verificador, estado e evidência física coerentes (D15), além da cronologia. |
| Sem prova | No perfil de laboratório, efeito none ou unknown, evidência ausente, nenhum hash/check e verificação não passed. Não equivale a sucesso nem a certeza sobre efeito desconhecido. |
| Ensino | Mesmo gate de confirmação e gravação D18; agora a prova exige cronologia coerente antes do ensino. |
| Referências | Listagem estática, critério e escopo continuam obrigatórios. resolve_reference usa receipt_correlated e verified_observation comuns; revalidate_reference herda a validação. |
| Fingerprint | Comparar conteúdo apenas após conferir critério, comando, evidência e prova comum. Hash igual não comprova identidade física. |

## Fluxo

```mermaid
flowchart TB
  a["Prova fornecida para ensino,<br/>referência ou fingerprint"]
  b{"Critério e contexto próprios<br/>da operação válidos?"}
  c["Validador comum de prova<br/>D15 + D19"]
  d{"Prova coerente?"}
  e["Recusar; não aprender<br/>nem resolver referência"]
  f["Aplicar somente a lógica autorizada<br/>da operação existente"]
  a --> b
  b -->|sim| c
  b -->|não| e
  c --> d
  d -->|não| e
  d -->|sim| f
```

## Telas D14
Mesa de interpretação, Aprendizado e Referências D14: recusar evidência temporalmente incoerente; não confirmar alias ou referência. Sem nova tela.

## Limites
O EXEGESE não executa, não altera autorização nem reconstrói datas. A comparação de instantes não autentica o relógio nem garante que a observação permaneça atual. Registros históricos não são migrados.

## Código
proof.py; learning.py (consumidor existente); reference.py: resolve_reference; content_reference.py: fingerprint; testes/test_interpretador_d19.py.

[Word com desenho](ARQUITETURA-D19.docx) · [Maquetes D14](ARQUITETURA-D14.docx) · [Verificação](VERIFICACAO-D19.md)
