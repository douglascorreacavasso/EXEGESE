# EXEGESE — revisão lógica D16

**0.1.0-d16.candidate.1** — complemento D14/D15.

A prévia de objetivo não deve emitir comandos para um conjunto de critérios reconhecidamente impossível. D16 acrescenta a mesma regra de coerência ao diagnóstico e à compilação estática existentes.

## Invariantes

| Regra | Decisão |
|---|---|
| Tamanho exato × limite | a.txt exige 9 bytes e no máximo 8. Incompatível. Dois tamanhos exatos diferentes também são incompatíveis. |
| Digest exato | Dois SHA-256 iguais a valores diferentes no mesmo caminho não descrevem um objetivo conjunto. |
| Mínimo de bytes | 3 ocorrências de “é” precisam de pelo menos 6 bytes UTF-8; não cabem em 5. Contagens de linhas e palavras dão limites inferiores conservadores. |
| Compatibilidade | 5 bytes e no máximo 5 são compatíveis. Caminhos distintos são independentes. IDs, ordem, critérios e capacidades continuam intactos. |
| Diagnóstico | Depois de validar slots, orçamento, seed e catálogo, marcar os índices incompatíveis como contradictory_criteria. No caso de slots inválidos, diagnosticar primeiro esses problemas. |
| Prévia | Compilar instruções por critério; antes de devolver o DAG tipado, recusar conjunto incompatível com ClarificationRequired. Sem comandos emitidos. |
| Semântica | Não alterar a missão, interpretar texto livre como autorização, fundir tarefas ou aprender aliases por inferência. |

## Fluxo

```mermaid
flowchart TB
  a["Objetivo tipado + catálogo"]
  b{"Slots, seed, catálogo<br/>e orçamento válidos?"}
  c{"Contradição necessária<br/>no mesmo caminho?"}
  d["Diagnóstico /<br/>esclarecimento"]
  e["Emitir prévia tipada<br/>sem executar"]
  a --> b
  b -->|não| d
  b -->|sim| c
  c -->|sim| d
  c -->|não| e
```

## Telas D14
Mesa de interpretação e Comandos/referências D14 continuam apresentando o diagnóstico e os índices originais. Não foram implementadas telas.

## Limites
Regra aplicada a preview_objective e diagnose_objective, não à tradução genérica de uma instrução isolada nem à prévia de uma sequência genérica. Sem solver, identidade física do arquivo ou snapshot entre leituras. O EXEGESE não aprova e não executa a missão.

## Código
objective.py: preview_objective; clarification.py: diagnose_objective; goal_logic.py; testes/test_interpretador_d16.py

[Word com desenhos](ARQUITETURA-D16.docx) · [Arquitetura e maquetes D14](ARQUITETURA-D14.docx) · [Verificação](VERIFICACAO-D16.md)
