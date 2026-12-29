# EXEGESE — revisão lógica D15

**0.1.0-d15.candidate.1**. Suplemento de D14, não expansão funcional.

A memória de aliases podia aceitar uma prova com hash autoconsistente, porém com caminho diverso ou métrica impossível. D15 exige que o conteúdo factual corresponda ao contrato e impede que uma string ou dicionário seja interpretado como sequência de IDs.

## Decisão

| Condição | Decisão |
|---|---|
| Dependências | Aceitar lista ou tupla de até 32 strings; recusar texto isolado, mapas, conjuntos, tipos incorretos, próprias ou repetidas. Preservar ordem recebida e identidade anterior. |
| Catálogo | Teach e translate usam o mesmo snapshot copiado pelo Interpreter; alteração no objeto original do chamador não muda o método durante a sessão. |
| Identidade do comando | Recompilar a instrução e exigir comando canônico igual. Nenhuma nova capacidade ou interpretação por aproximação. |
| Prova para aprender | Exigir recibo de sucesso não fixture, escopo e comando correlacionados, efeito verificado, verificador e hash/checagens corretos. |
| Semântica da prova | Nome/path exato quando aplicável; limites e tipo inteiro real, lista ordenada sem duplicatas, contagem coerente com bytes e literal UTF-8. |
| Memória e política | Somente operador confirmado ensina. Se a prova não é válida, nenhuma nova entrada fica na memória; alias aprendido continua sujeito ao catálogo e escopo atuais. |

## Fluxograma

```mermaid
flowchart TB
  a["Ensinar alias / traduzir"]
  b["Dependências tipadas<br/>e catálogo válido?"]
  c["Traduzir ou recompilar<br/>comando exato"]
  d["Tipo de solicitação?"]
  e["Prova correlacionada<br/>e observação coerente?"]
  f["Persistir alias<br/>sem conceder autoridade"]
  g["Emitir comando tipado<br/>sem execução"]
  h["Recusar / esclarecer<br/>sem novo aprendizado"]
  a --> b
  b -->|sim| c
  b -->|não| h
  c --> d
  d -->|ensino confirmado| e
  d -->|tradução normal| g
  d -->|ensino não confirmado| h
  e -->|sim| f
  e -->|não| h
```

## Casos

| Caso | Resultado |
|---|---|
| Referência falsa | Comando medir a.txt, evidência traz outro.txt e hash correto. Recusar ensino. |
| Métrica impossível | Três ocorrências de “abc” não cabem em cinco bytes. Recusar, mesmo se hash e recibo parecem coerentes. |
| Dependência inválida | “abc” isolado não se transforma em IDs a, b, c. A chamada deve entregar lista/tupla explícita. |
| Observação sem match | Listagem vazia verificada pode fundamentar o significado do alias “listar arquivos”; não garante que a meta de missão de localizar um arquivo foi atingida. |

## Telas D14
Mesa de interpretação mantém entrada, semântica e contrato. Comandos e referências mostram dependências já tipadas. Histórico e aprendizado mostra apenas ensino aceito e prova correlacionada; erro de prova é motivo de recusa, não aprendizado negativo automático. Nenhuma nova tela.

## Limites
Validação é estrutural e semântica mínima, não autenticação de um fornecedor externo nem prova da realidade física. Não existe treinamento neural novo ou compreensão irrestrita; regras, catálogo e aliases explícitos continuam sendo os mesmos.

## Código
core.py: interpret; learning.py: LearningInterpreter.teach e catálogo; proof.py; testes/test_interpretador_d15.py

[Word com desenho](ARQUITETURA-D15.docx) · [Arquitetura e maquetes D14](ARQUITETURA-D14.docx) · [Evidência D15](VERIFICACAO-D15.md)
