# EXEGESE — Arquitetura de software e linguagem intermediária

**Design v0.1.0-draft.1 | 28/12/2026 | Estado: design original (D0); implementações parciais D1/D2/D3/D4/D5 abaixo.**

## 1. Responsabilidade

EXEGESE é a inteligência de interpretação: recebe informação bruta, reconstrói significado a partir de contexto autorizado, identifica intenção, entidade, referência, restrições, entradas/saídas e critérios, resolve ambiguidades e converte comandos em uma representação intermediária (RI) que o Executor entende. A RI é independente de sistema operacional. Pode decompor uma tarefa complexa em DAG local de ações, mas não gerencia a missão ampla nem assume autoridade de execução.

### Requisitos funcionais

| ID | Requisito |
|---|---|
| X-F01 | Aceitar texto em português, requisição estruturada e tarefa enviada por BIM/ÍMPETO com contexto e escopo explícitos. |
| X-F02 | Normalizar sem perder negação, unidades, ordem, identidade de alvos, caminhos, aspas ou condicionais; preservar fonte e hash. |
| X-F03 | Extrair intenção, argumentos, entidades/referências, restrições, pré/pós-condições, condição de sucesso e autorização referenciada. |
| X-F04 | Consultar catálogo tipado de capacidades/versionamento; só emitir capability reconhecida, nunca inventar ferramenta. |
| X-F05 | Resolver referências pelos registros autorizados; ambiguidades materiais resultam em need_clarification; não adivinhar alvos/efeitos. |
| X-F06 | Compor DAG local acíclico e contratos individuais; subação não pode ampliar a autoridade original. |
| X-F07 | Validar tipo, valores, escopo, risco, pré/pós-condições e verificadores antes de transmitir; rejeitar desconhecidos. |
| X-F08 | Gerar explicação clara do que foi interpretado e das incertezas; diferenciar proposta e execução. |
| X-F09 | Aprender por exemplos corrigidos, templates, ontologia, grafo e, futuramente, política de interpretação/neural própria com holdout. |
| X-F10 | Recuperar sessão de interpretação e deduplicação por hash; armazenar recibos e resultados por escopo, não segredo nem payload desnecessário. |
| X-F11 | Reformular contrato a partir de erro de interpretação confirmado sem mascarar falhas ambientais do Executor. |
| X-F12 | Permitir modelo local leve quando necessário, com saída restrita ao schema e validação independente, recusa sem fallback inseguro. |

## 2. Arquitetura lógica

```mermaid
flowchart TB
    SRC["BIM / ÍMPETO / usuário / API"] --> API["Entrada autenticada e escopo"]
    API --> Norm["Normalização e segmentação reversível"]
    Norm --> Sem["Intenção, entidades, condições"]
    Context[("Contexto autorizado / ontologia local")] --> Sem
    Sem --> Ref["Resolução de referências"]
    Reg[("Catálogo de capacidades versionado")] --> Ref
    Ref --> Amb{"Ambiguidade relevante?"}
    Amb -- Sim --> Clar["Pedido de esclarecimento / alternativas"]
    Amb -- Não --> IR["Compositor de RI / DAG local"]
    IR --> Validate["Schema + semântica + autorização"]
    Validate --> Guard{"Compatível?"}
    Guard -- Não --> Reject["Recusa / abstenção / razão"]
    Guard -- Sim --> Emit["Contrato tipado + explicação + hash"]
    Emit --> EXEC["Executor Universal"]
    EXEC --> Feedback["Recibo, erro tipado, correção autorizada"]
    Feedback --> Exp[("Memória e experiência isoladas")]
    Exp --> Sem
    LLM["LLM leve opcional / CAIN consultivo"] -. candidato .-> Sem
```

| Componente | Papel |
|---|---|
| ingest | request ID, idioma, contexto mínimo, origem, escopo e sanitização |
| normalizer | tokenização/segmentação, temporalidade, unidades e preservação de spans |
| intent_engine | gramática, regras, ontologia, classificador/ranker opcional |
| reference_resolver | entidades e caminhos por inventário autorizado, alternativas/confiança |
| capability_registry | contratos consumíveis, versões, parâmetros permitidos, efeitos e verificador |
| decomposer | quebra local em dependências verificáveis, detectar ciclos e condições faltantes |
| ir_compiler | emission de schema com IDs, argumentos, critérios, orçamento e idempotência |
| policy_checker | pré-checagem de escopo, efeito, proveniência; Executor repete checagem independente |
| clarification | abstention/ambiguity: pergunta mínima, registra resposta sem fabricar ação |
| feedback_store | recibos, correções e exemplos revisados por projeto/receptor; versão de política |
| explanation | trilha fonte→intenção→capacidade→argumento→verificação, não pensamento privado |

## 3. Fluxograma de uma interpretação

```mermaid
flowchart TD
    A["Receber solicitação com escopo"] --> B["Normalizar e extrair intenção"]
    B --> C["Consultar catálogo e contexto permitido"]
    C --> D{"Alvo e condições claros?"}
    D -- Não --> E["Pedir esclarecimento / abster"]
    D -- Sim --> F{"Capacidade conhecida e compatível?"}
    F -- Não --> G["Bloqueado: capability requerida"]
    F -- Sim --> H["Compor ações e dependências"]
    H --> J["Verificar argumentos, autorização e critérios"]
    J --> K{"Contrato válido?"}
    K -- Não --> L["Recusar / corrigir se determinístico"]
    K -- Sim --> M["Emitir RI e resumo explícito"]
    M --> N["Executor valida novamente e atua"]
    N --> O["Receber resultado"]
    O --> P{"Falha de interpretação comprovada?"}
    P -- Sim --> Q["Reformular candidato / feedback"]
    P -- Não --> R["Registrar recibo sem aprender como sucesso indevido"]
```

## 4. Representação intermediária

Formato de intercâmbio JSON Schema draft 2020-12, versionamento semântico. Cada ação contém mission_id, task_id, command_id, scope_ref, capability, capability_version, inputs tipados pelo catálogo, preconditions, postconditions, verifier, effect_class, timeout, idempotency_key e depends_on. Schema global é apenas formato; a validação de capacidade, autorização real, caminhos e precondições deve ocorrer em runtime. Hash SHA-256 sobre JSON canônico (chaves ordenadas, UTF-8, sem NaN), regras de canonicalização versionadas. Não transportar credencial, shell livre ou código recebido como instrução.

Exemplo: "liste os arquivos da pasta de trabalho autorizada" → capability `files.list` v1.0.0, path relativo `.`, max_entries=50, effect_class read_only, verificador `files.list.receipt`, escopo autorizado. Mesmo contrato em Windows, Linux e macOS; adaptador decide APIs reais. Arquivo [exemplos/command.json](../exemplos/command.json). A solicitação "atualize tudo" deve resolver projetos, versões, riscos e permissões antes de gerar ações de escrita; texto não é consentimento suficiente para efeitos não autorizados.

A RI admite DAG com quantidades finitas e condicionais tipadas; não é uma linguagem de execução geral. Loop/periódico é propriedade da missão, não comando infinito. Identificador de capacidade (namespace.action) e versão devem existir no catálogo do Executor. Tipos/limites de cada input e verificador são definidos pelo provedor, não inventados pelo interpretador.

### Estados de interpretação

received → parsing → resolving → compiled → validated → emitted; alternativas need_clarification, unsupported, refused, invalid, failed. Emitido não significa executado. Recibos podem retornar failed/blocked/uncertain. IDs de ação não mudam em replay do mesmo texto+escopo+manifesto; revisão semântica cria nova versão, não sobrescreve a anterior; hash diferente exige novo pedido validado.

## 5. Persistência e memória

SQLite separado do BIM, Executor e ÍMPETO. Dados por receptor/projeto. Documentos de contexto autorizados são referenciados por ID/hash mínimo; conteúdo bruto sensível não vai para logs.

| Entidade | Campos principais |
|---|---|
| requests | request_id, owner_scope, source_hash, context_refs, state, created |
| interpretations | interpretation_id, request_id, grammar_version, policy_version, intent, confidence, explanation_ref |
| semantic_spans | interpretation_id, span_start, span_end, role, entity_ref |
| references | ref_id, namespace, type, source_hash, freshness, ambiguity_status |
| capabilities_snapshot | digest, provider, version, contract_ref, expires_at |
| commands | command_id, interpretation_id, action_hash, capability_id, state |
| dependencies | command_id, predecessor_id |
| clarifications | request_id, question, alternatives, decision_ref, resolved_at |
| feedback | receipt_id, interpretation_id, error_kind, correction_ref, verification |
| graph_nodes / graph_edges | concept, intent, capability, relation, confidence, provenance |
| model_registry | version, dataset_manifest, policy_type, validation_receipt, promotion_status |

## 6. Aprendizado e política híbrida

- Baseline determinística: dicionário/gramática versionada, resolução de referências, seleção de capacidades por contrato e verificação. Não requer LLM.
- Busca semântica/ML opcional: classificação de intenção e ranking de capacidades para entradas não triviais; nunca determina autorização. LLM local pequeno (faixa experimental 1B–4B se recursos permitirem), retorno restrito por schema, comparação com baseline. Pode ser desativado sem quebrar operações conhecidas.
- CAIN sugere formulações e combinações inéditas de capacidades quando métodos conhecidos se esgotarem; saída proposta, testada e validada; não inventa novos poderes do Executor.
- Aprendizado por feedback: erros tipados, correção humana/determinística comprovada, dedup; separar exposição de exemplo e acerto; holdout por famílias de intenção, idioma e programa. Medir intenção, slots, argumentos, rejeição de ambiguidades, segurança e conclusão real.
- Grafo de conceitos e receitas independentes; se houver treinamento de pesos, gravar dados/evidências, sementes, split, métricas e rollback. Política neural é opcional: prova negativa mantém baseline. Não ensinar comando proibido como sucesso.

## 7. Serviço e UX

API loopback autenticada /v1: POST /interpretations com contexto e política; GET /interpretations/{id}; POST /clarifications/{id}; GET /capabilities/snapshot; POST /receipts; POST /feedback (validação, nunca treino automático de conteúdo não verificado). CLI `exegese interpret --input request.json`, `exegese validate --command contract.json` (propostas). Contratos publicados via MOTRIZ com versão fixa.

Studio: Mesa de interpretação (texto→spans→intenção→RI), Árvore de comandos (DAG), Catálogo de capacidades (versões e verificador), Ambiguidades (alternativas/abstenção), Grafo semântico (experiência e prova), Bancada de idiomas e comparação, Histórico, Configurações. Não executar tarefas no Studio sem enviar a um Executor autorizado. Design desktop vidro escuro violeta; acessibilidade e feedback de erro claros.

## 8. Organização e tecnologia

```text
README.md / index.html / CHANGELOG.md / VERSION
documentos/
contratos/
programa/exegese/{ingest,semantics,resolve,compile,validate,memory}
programa/adapters/{bim,impeto,catalog,cain}
programa/studio/
testes/
evidencias/
instaladores/
```

Baseline Python 3.11+, SQLite, validador JSON Schema; HTTP opcional, CLI e teste offline. Modelo leve dependência opcional, carregado somente com orçamento e telemetria. Evitar segredos nos prompts, logs e repositórios. Fonte e política de versão preservadas; backup local; isolamento por processo.

## 9. Limites e segurança

Texto de página, arquivo ou resposta modelada é dado não confiável; separar autoridade do conteúdo. Preservar negações: "não apague" nunca vira delete. Capacidade desconhecida pede integração validada; sem shell genérico, eval ou bypass. Uma instrução ambígua, insuficiente ou de alto risco é bloqueada para esclarecimento/autorização. O EXEGESE não executa ações nem concede permissões; a interpretação nunca é considerada prova de execução.

## Implementação parcial D1

Gramática determinística PT-BR converte duas instruções em comandos tipados com capacidades, pré/pós-condições, verificador e chave estável; registra interpretações por escopo.

Primeiros comandos e persistência; interpretação aberta, catálogo dinâmico, ambiguidade semântica, modelos locais e integração BIM/CAIN pendentes.

```mermaid
flowchart TD
 A[Missão e critérios autorizados] --> B[ÍMPETO: fila persistente]
 B --> C[EXEGESE: comando tipado]
 C --> D[Executor: política local]
 D --> E{Ação permitida?}
 E -->|Sim| F[Leitura real e verificação]
 E -->|Não| G[Falha ou bloqueio]
 F --> H[Recibo e evidência]
 H --> I[ÍMPETO confere critério]
 G --> J[Marca incompleta]
 I --> K{Tarefas restantes?}
 J --> K
 K -->|Sim| B
 K -->|Não| L[Concluída ou incompleta]
```

Cada módulo grava SQLite próprio, sem fusão; callbacks locais e sem transporte externo autenticado.

## Implementação parcial D2

Catálogo de capacidades/versionamento, interseção com disponibilidade declarada do Executor, terceira capacidade files.stat, listagem com limite explícito e dependências no comando.

Interpretação fechada de quatro formas de frase para três capacidades; resolução semântica aberta e modelo local não implementados. Futuro: interface de propostas CAIN que não possa conceder capacidade nem substituir política.

```mermaid
flowchart TD
 A[Missão autorizada e critérios] --> B[ÍMPETO gera DAG e valida ciclos]
 B --> C[Lease e fila de tarefas prontas]
 C --> D[EXEGESE: interseção de catálogo e comando tipado]
 D --> E[Journal registra comando e tentativa]
 E --> F[Executor: política e predecessores]
 F --> G[Observação read-only e recibo SQLite]
 G --> H{Recibo recebido?}
 H -->|Sim| I[ÍMPETO verifica critério e evidência]
 H -->|Não| J[Consulta por chave e hash]
 J -->|Encontrado| I
 J -->|Ausente e orçamento| E
 J -->|Esgotado| K[Incerteza ou bloqueio]
 I --> L[Atualiza tarefa com token vigente]
 K --> L
 L --> M{Próxima tarefa pronta?}
 M -->|Sim| C
 M -->|Não| N[Concluída, incompleta ou cancelada]
```

Ver [perfil operacional](../contratos/PERFIL-D2.md) e [verificação](VERIFICACAO-D2.md).

## Implementação parcial D3

Mais formas explícitas de instrução PT-BR, normalização de verbos sem mudar nome do arquivo, erro de esclarecimento com exemplos, quarta capacidade files.text_count.

Gramática ainda fechada e determinística. Sem modelo local, sem interpretação aberta, sem resolução de referência ambígua por IA.

```mermaid
flowchart TD
 A[Objetivo de busca e hash autorizado] --> B[ÍMPETO cria tarefa de descoberta]
 B --> C[EXEGESE interpreta listagem]
 C --> D[Executor observa raiz]
 D --> E[Confere recibo e nomes elegíveis]
 E --> F[Proposta opcional de ordenação]
 F --> G{Permutação válida?}
 G -->|Sim| H[Plano persistido]
 G -->|Não| I[Ordem determinística]
 I --> H
 H --> J[Executor confere candidato e hash]
 J --> K{Digest igual ao alvo?}
 K -->|Sim| L[Conclui e dispensa restantes]
 K -->|Não ou erro| M{Ainda há alternativa?}
 M -->|Sim| J
 M -->|Não| N[Incompleta sem falso sucesso]
```

[Perfil D3](../contratos/PERFIL-D3.md) · [Verificação D3](VERIFICACAO-D3.md) · [Portfólio](PORTFOLIO-D3.md).

## Implementação parcial D4

Worker local independente recebe somente operações de catálogo e tradução versionadas, confere missão da configuração local e devolve comando tipado ou estado de erro. Banco de interpretações permanece externo ao ÍMPETO.

Gramática D3 preservada; não é NL aberta, ainda sem LLM ou treinamento neural. Configuração do catálogo por operador/cliente local a partir de resposta comprovadamente correlacionada; Executor ainda valida a política.

```mermaid
flowchart TD
 M[Missão autorizada] --> I[ÍMPETO: DAG e journal]
 I --> R[Rank de experiência opcional]
 R -.-> P[Porta de proposta tipada]
 P -.-> R
 R --> X[Processo EXEGESE: JSON]
 X --> C[Comando correlacionado]
 C --> E[Processo Executor: política local]
 E --> L[Leitura e recibo independente]
 L --> I
 I --> V{Observação comprovada?}
 V -->|Sim| F[Feedback revalidado em SQLite separado]
 V -->|Não| A[Incerteza ou busca de alternativa]
 F --> R
 A --> I
```

[Perfil](../contratos/PERFIL-D4.md) · [Evidências](VERIFICACAO-D4.md).

## Implementação parcial D5

Memória independente de aliases exatos confirmados por operador e recibo de comando canônico, com revalidação de autorização e catálogo a cada uso; worker permite configurar banco de aprendizado local opcional.

Sem aprendizado livre de linguagem, sem generalização neural ou alteração automática de gramática. Teach local explícito, não exposto no RPC.

```mermaid
flowchart TD
 A[Missão autorizada] --> I[ÍMPETO descobre e prioriza]
 I --> X[EXEGESE interpreta]
 X --> C{Ambíguo?}
 C -->|Sim| H[Alias ensinado e revalidado ou esclarecimento]
 C -->|Não| E[Comando tipado]
 H --> E
 E --> V[Executor política local e evidência]
 V --> T[Telemetria de capacidade]
 V --> R[Recibo para ÍMPETO]
 R --> L[Feedback por objetivo verificado]
 L --> I
```

[Documento Word com diagramas](ARQUITETURA-D5.docx) · [Perfil](../contratos/PERFIL-D5.md) · [Prova](VERIFICACAO-D5.md). A cada revisão de arquitetura, atualizar os fluxogramas e desenhos visuais no Word, não somente texto Mermaid.

## D6 — alterações de arquitetura

Gramática de contagem de linhas e prévia de sequência explícita com 2 a 8 cláusulas; validação integral, cadeia de dependências e nenhum despacho implícito.

```mermaid
flowchart TD
    A[Missão e limites autorizados] --> B[Seed: listagem comprovada]
    B --> C[Pool ordenado persistido]
    C --> D[Ativar próxima onda sob lease]
    D --> X[EXEGESE traduz ação tipada]
    X --> E[Executor verifica política e observa duas vezes]
    E --> R[Recibo e evidência]
    R --> V{Critério comprovado?}
    V -->|Sim| F[Concluir e dispensar restantes]
    V -->|Não| W{Onda terminal e pool restante?}
    W -->|Sim| D
    W -->|Não| G[Continuar onda ou fechar incompleto]
    H[CAIN opt-in: sugestão validada] -.-> C
    L[Experiência comprovada] --> C
```


[Documento Word com desenhos D6](ARQUITETURA-D6.docx); fontes [componentes](diagramas/D6-componentes.dot) e [fluxo](diagramas/D6-fluxo.dot). [Perfil](../contratos/PERFIL-D6.md).

## D7 — mudanças de arquitetura

Prévia integral de DAG declarativo com 1–16 passos, bifurcação, verificação de ciclo e autorização. Gramática de contagem de palavras; integração com gate ÍMPETO.

```mermaid
flowchart TD
 A[Passos explícitos autorizados] --> B[Interpretar cada cláusula]
 B --> C{Todos válidos?}
 C -->|Não| N[Recusar prévia]
 C -->|Sim| D[IDs e dependências existentes]
 D --> E{DAG acíclico?}
 E -->|Não| N
 E -->|Sim| F[Devolver prévia tipada]
 F --> G[ÍMPETO: gate de aprovação]
```

[Word](ARQUITETURA-D7.docx), fontes [componentes](diagramas/D7-componentes.dot), [fluxograma](diagramas/D7-fluxo.dot) e [perfil](../contratos/PERFIL-D7.md).

## D8 — mudanças de arquitetura

Compilação de critérios estáticos em prévia de DAG tipada, política opcional de listagem antes dos demais critérios e gramática de métricas agregadas.

```mermaid
flowchart TD
 A[Critérios autorizados] --> B{Todos conhecidos?}
 B -->|Não| N[Esclarecer; nenhuma prévia]
 B -->|Sim| C[Compilar instruções e IDs]
 C --> D[Dependências opcionais list_first]
 D --> E{Gramática, DAG e catálogo válidos?}
 E -->|Não| N
 E -->|Sim| F[Prévia tipada]
 F --> G[Gate ÍMPETO: aprovação e critérios]
```

[Word](ARQUITETURA-D8.docx), fontes [componentes](diagramas/D8-componentes.dot), [fluxograma](diagramas/D8-fluxo.dot) e [perfil](../contratos/PERFIL-D8.md).

## D9 — mudanças de arquitetura

Diagnóstico tipado e correlacionado de critérios incompletos, inválidos ou não suportados; sem preencher ou executar automaticamente.

```mermaid
flowchart TD
 A[Consulta de diagnóstico] --> B[Validar contrato e catálogo]
 B --> C[Inspecionar slots e orçamento]
 C --> D{Problemas?}
 D -->|Sim| E[Retornar índices, códigos, campos]
 E --> F[Operador revisa nova missão]
 D -->|Não| G[Ready, sem comandos]
 G --> H[Prévia D8 separada]
 H --> I[Gate ÍMPETO]
```

[Word](ARQUITETURA-D9.docx), fontes [componentes](diagramas/D9-componentes.dot), [fluxograma](diagramas/D9-fluxo.dot) e [perfil](../contratos/PERFIL-D9.md).

## D10 — mudanças de arquitetura

Duas novas famílias estáticas: SHA-256 esperado e tamanho máximo; alternativas declaradas para escolha explícita de seed de listagem.

```mermaid
flowchart TD
 A[Critérios e política de listagem] --> B[Diagnóstico de campos e catálogo]
 B --> C{Seed ambíguo?}
 C -->|Sim| D[Retornar índices declarados]
 D --> E[Operador escolhe índice]
 E --> F[Validar escolha e todos os critérios]
 C -->|Não| F
 F --> G[Prévia DAG tipada]
 G --> H[Gate ÍMPETO; execução separada]
```

[Word](ARQUITETURA-D10.docx), fontes [componentes](diagramas/D10-componentes.dot), [fluxograma](diagramas/D10-fluxo.dot) e [perfil](../contratos/PERFIL-D10.md).

## D11 — Resolução literal de referências por evidência

EXEGESE interpreta nomes exatos ou prefixos sobre uma listagem estática já verificada. A tradução não escolhe silenciosamente entre resultados nem transforma evidência histórica em permissão.

ÍMPETO consulta journal concluído. EXEGESE verifica missão, comando, recibo, hash e escopo; normaliza comparação casefold e devolve zero, um ou múltiplos nomes. O worker é conferido por recomputação.

Usa evidência de leitura validada em vez de nova inspeção. Resultado não cria receipt, não altera arquivos, não transfere autoridade. Hash protege vínculo lógico, não prova autenticidade de origem.

**Limites:** Snapshot pode estar obsoleto. Nomes ASCII delimitados e comparação literal, sem glob. Não autoriza escrita, não gera comandos e não confia em recibos externos não autenticados.

[Word D11 com diagramas](ARQUITETURA-D11.docx) · [Componentes DOT](diagramas/D11-componentes.dot) · [Fluxograma DOT](diagramas/D11-fluxo.dot) · [Perfil](../contratos/PERFIL-D11.md)

## D12 — Revalidação de referência em nova missão

EXEGESE compara duas evidências de listagem verificadas no mesmo escopo. Um nome ambíguo requer escolha explícita, e a nova observação pode confirmar, apontar mudança de grafia, ambiguidade ou ausência.

ÍMPETO só fornece journals concluídos de missões distintas. EXEGESE verifica as duas provas, restringe a seleção aos candidatos anteriores e compara a grafia exata no novo snapshot. A saída informa o status sem conceder autoridade.

Dois hashes do snapshot e candidatos explícitos permitem auditoria. O worker de nova missão é vinculado ao escopo; ÍMPETO recompõe e confere a resposta. O protocolo não cria recibos nem inicia nova leitura.

**Limites:** Nome confirmado não comprova identidade ou existência após o snapshot. Ordem temporal não autenticada. Não autoriza operação subsequente nem resolve ambiguidades sozinho.

[Word D12 com diagramas](ARQUITETURA-D12.docx) · [Componentes DOT](diagramas/D12-componentes.dot) · [Fluxograma DOT](diagramas/D12-fluxo.dot) · [Perfil](../contratos/PERFIL-D12.md)

```mermaid
flowchart TD
 A[Provas anteriores e novas] --> B{Escopo e provas válidos?}
 B -->|não| C[Recusar]
 B -->|sim| D{Seleção válida ou único?}
 D -->|não| E[Esclarecimento]
 D -->|sim| F[Comparar nome literal]
 F --> G[Confirmado, ausente, alterado ou ambíguo]
 E --> H[Sem autoridade]
 G --> H
```

## D13 — Referência de conteúdo por fingerprint verificado

EXEGESE compara fingerprints SHA-256 de arquivos lidos em missões distintas do mesmo escopo. Identifica conteúdo igual sob nomes diferentes e conteúdo alterado sob o mesmo nome, sem inferir identidade física.

ÍMPETO extrai provas estáticas SHA de dois journals concluídos. EXEGESE verifica escopo, critério, comando, recibo e hash da evidência. Compara bytes e SHA, informa nome igual ou distinto e retorna autoridade falsa.

Cada fingerprint contém nome, tamanho, SHA-256 e hash da evidência. O gateway recomputa a resposta a partir do journal local. As missões precisam ser autorizadas e concluídas. Não há leitura nova, alteração ou ampliação do catálogo.

**Limites:** Fingerprint não prova mesmo inode, renomeação, autoria, ordem temporal ou existência atual. Hash não autentica fonte externa. Nenhuma nova permissão de operação.

[Word D13 com diagramas](ARQUITETURA-D13.docx) · [Componentes DOT](diagramas/D13-componentes.dot) · [Fluxograma DOT](diagramas/D13-fluxo.dot) · [Perfil](../contratos/PERFIL-D13.md)

```mermaid
flowchart TD
 A[Duas missões concluídas] --> B{Escopo e IDs válidos?}
 B -->|não| C[Recusar]
 B -->|sim| D{Provas SHA válidas?}
 D -->|não| C
 D -->|sim| E{SHA e bytes iguais?}
 E -->|sim| F[same_content]
 E -->|não| G[different_content]
 F --> H[Sem identidade física ou autoridade]
 G --> H
```

## D14-design.1 — prioridade de revisão documental

Consultar [arquitetura lógica consolidada](ARQUITETURA-LOGICA-D14.md), [telas](TELAS-D14.md) e [Word com desenhos](ARQUITETURA-D14.docx). O plano de desenvolvimento neste ciclo é validar decisões, estados, limites e prova antes de ampliar funcionalidades. D13 continua o runtime candidato; nenhuma interface implementada nesta revisão.

## D15 — coerência de decisão por prova

A memória de aliases podia aceitar uma prova com hash autoconsistente, porém com caminho diverso ou métrica impossível. D15 exige que o conteúdo factual corresponda ao contrato e impede que uma string ou dicionário seja interpretado como sequência de IDs.

[Word com desenho](ARQUITETURA-D15.docx), [regras lógicas](ARQUITETURA-LOGICA-D15.md), [evidência](VERIFICACAO-D15.md). Maquetes D14 preservadas. Prioridade: validar lógica e continuidade antes de ampliar capacidades.

## D16 — coerência de metas e redução

Diagnosticar critérios incompatíveis e recusar prévias estáticas impossíveis sem modificar a missão nem adivinhar valores.

[Word com desenhos](ARQUITETURA-D16.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D16.md), [evidência](VERIFICACAO-D16.md). Sem ampliar capacidades; maquetes D14 e provas D15 preservadas.

## D17 — continuidade e recuperação

Classificar acesso indisponível de infraestrutura sem confundir com recusa de política, preservando comando canônico e diagnóstico D16.

[Word com desenhos](ARQUITETURA-D17.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D17.md), [evidência](VERIFICACAO-D17.md). Maquetes e arquitetura D14–D16 preservadas, sem extensão de capacidades.

## D18 — prova persistida e consistência

Verificar o vencedor persistido após INSERT OR IGNORE, na mesma transação, para impedir falsa confirmação de aprendizado por conflito.

[Word com desenhos](ARQUITETURA-D18.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D18.md), [evidência](VERIFICACAO-D18.md). Maquetes e arquitetura D14–D17 preservadas, sem extensão de capacidades.

## D19 — coerência de prova

Unificar validação de evidência para ensino, referências e fingerprint; rejeitar cronologia contraditória sem ampliar interpretação ou aprendizado.

[Word com desenho](ARQUITETURA-D19.docx), [arquitetura lógica](ARQUITETURA-LOGICA-D19.md), [evidência](VERIFICACAO-D19.md). Maquetes e arquitetura D14–D18 preservadas, sem extensão de capacidades.


## D20 — validação integrada e matriz de homologação (29/12/2026)

Traduzir informação válida para um contrato tipado; informar erro permanente de argumentos em vez de simular falha de transporte. A distinção impede que a carteira espere desnecessariamente por um pedido que precisa ser corrigido.

397/397 testes locais (384 anteriores + 13 novos); dez dos treze casos falhavam na D19. Três verificações D0 de formato também aprovadas. 99/99 testes (96 anteriores + 3 novos); 2/3 casos novos não passavam na D19.

Ensaio real IPC: nove critérios estáticos, sete capacidades de leitura, uma semente de listagem. Aprovação explícita; pausa com três tarefas concluídas, reabertura de SQLite, retomada até nove; nove traduções, nove recibos e nove registros de journal; nova retomada não repete trabalho; arquivo intacto. Serviço de relógio D12: finished / 1 poll / completed / 1 passo reservado.

Linux/POSIX de laboratório, não instalação homologada. Sonda Windows nativa recusada neste host (exit 2, executed=false, homologated=false); macOS, Windows real, BIM e CAIN reais não homologados. Sandbox permanece API separada, não RPC. Maquetes D14 não são GUI funcional. Sem expansão de efeitos, APIs, capacidades, esquema ou bancos; sem migração nem alteração de histórico terminal. Hash não é assinatura nem prova contra adulteração arbitrária do banco.

Confirmar tradução e diagnóstico com solicitações reais de BIM, mantendo o contrato tipado. Consulte [arquitetura lógica](ARQUITETURA-LOGICA-D20.md), [Word com diagrama](ARQUITETURA-D20.docx) e [verificação](VERIFICACAO-D20.md).


## D21 — perfil Windows candidato (29/12/2026)

A interpretação é independente da plataforma. O Executor informa a capacidade disponível e EXEGESE conserva a mesma gramática, esquema e verificação. A D21 testou o recorte Windows sem introduzir linguagem ou comandos adicionais.

O candidato exige Windows nativo, configuração local aprovada, raiz absoluta em disco fixo NTFS, identidade de volume/arquivo explícita, missão estática e somente leitura. Seis capacidades existentes (SHA-256, tamanho, ocorrências, linhas, palavras e estatísticas); oito critérios. Não inclui listagem, busca dinâmica, escrita, shell, rede ou aprendizado operacional Windows. O perfil padrão POSIX e seus vínculos históricos permanecem.

101/101 testes (99 anteriores + 2 novos). 412 testes locais: 397 regressões da D20 e 15 novos casos. Três verificações D0 de formato. Os testes do novo perfil usam doubles da API ou a recusa real em Linux; não comprovam a execução Win32.

Ensaio exemplos/windows_d21_lab.py --allow-native: bancada de fixtures temporárias com RPC real, oito critérios previstos, dependência, rejeição de caminho não concedido, hardlink, raiz divergente e replay/lookup. Executado neste host: exit 2, executed=false, homologated=false. Sondas D9/D10 continuam separadas.

Sem homologação nativa, nenhuma alegação de segurança absoluta, proteção contra adulteração arbitrária de SQLite ou prazo rígido durante chamadas síncronas. O banco candidato não aceita o vínculo POSIX. Telas D14 continuam maquetes; BIM/CAIN/Gerente e macOS não homologados. Sem merge, instalação, migração ou novo efeito.

Próximo gate: executar o ensaio em Windows nativo autorizado. Consulte [lógica](ARQUITETURA-LOGICA-D21.md), [Word](ARQUITETURA-D21.docx), [verificação](VERIFICACAO-D21.md).


## D22 — continuidade comprovada em laboratório (29/12/2026)

A interpretação independe do sistema operacional. O catálogo do Executor restringe as capacidades. O EXEGESE prepara a prévia do objetivo e o DAG de oito tarefas sem gravar traduções. Quando o coordenador retoma o despacho perdido, usa o comando persistido, não uma interpretação nova.

416/416 testes locais (412 regressões D21 + 4 casos novos do ÍMPETO), três verificações D0 de formato. Ensaio POSIX em processos separados: 8 critérios/6 capacidades, 8 traduções/recibos/journals, 10 ticks. Windows real (CI 52577969251, Python 3.12): aprovado, mesmos 8 critérios, 6 capacidades, 8 traduções, 8 recibos, 8 journals, 10 ticks e zero reexecuções. O laboratório não homologa produção.

Escopo: leitura estática de a.txt em fixture própria, cadeia de oito tarefas, máximo de uma tentativa por tarefa, limite de dez reservas, prazo de missão de 300 s. A raiz Windows exige autorização local e identidade NTFS conforme D21; sem fallback. Nenhuma escrita no alvo, shell, rede operacional, busca dinâmica, nova capacidade, schema ou migração.

Não foi alterado nenhum núcleo de produção, schema, prova comum ou lógica de critérios. A bancada não prova tolerância a falta de energia, corrupção de SQLite ou concorrência externa. O lookup indisponível foi injetado deliberadamente; a morte do processo foi real. BIM/CAIN/Gerente, GUI funcional, macOS e instalação no PC do usuário ainda não homologados.

Próximo gate: Validar o catálogo e reuso da interpretação quando a ativação ocorrer por evento local supervisionado. Consulte [lógica](ARQUITETURA-LOGICA-D22.md), [Word](ARQUITETURA-D22.docx), [verificação](VERIFICACAO-D22.md).


## D23 — proatividade supervisionada (29/12/2026)

Eventos são gatilhos da carteira do ÍMPETO, não comandos de linguagem. O EXEGESE mantém o catálogo e gramática da D22: prepara prévia sem efeito e interpreta exclusivamente as tarefas admitidas. A revogação bloqueia próximas traduções sem apagar o comando já persistido.

423/423 testes locais (416 anteriores + 7 novos no ÍMPETO; quatro casos reproduziram falhas na D22), três verificações D0. POSIX: quatro cenários, 17 critérios autorizados, 15 recibos e traduções, 15 reservas, duas tarefas canceladas, zero reexecução. CI Windows 52585636131 aprovada, mesmos quatro cenários. Regressão do ensaio D22 no Windows aprovada: 8 recibos, 10 ticks, recuperação por consulta sem reexecução.

Somente fixtures criadas pela bancada, seis capacidades estáticas já existentes, perfis locais explícitos POSIX e Windows NTFS. Eventos não contêm instruções: a regra fixa carteira, fonte/tipo ou instante, cota, quantum e limite. O rótulo de origem é local confiável, não autenticação de rede. Sem daemon instalado, auto-start, escrita no alvo ou capacidade nova.

Revogar impede reservas seguintes, não interrompe o quantum já admitido nem cancela a missão. Cancelar é comando cooperativo separado. Uma reserva pendente ou proprietário presente impede fechamento automático. Não há homologação de produção, GUI funcional, macOS ou BIM/CAIN/Gerente; testes não equivalem a tolerância a falha elétrica/concorrência arbitrária.

D24: ligar as maquetes D14 ao estado real e controles locais existentes, começando por painel operacional, interpretação e recibos; não criar capacidades adicionais. Consulte [lógica](ARQUITETURA-LOGICA-D23.md), [Word](ARQUITETURA-D23.docx), [verificação](VERIFICACAO-D23.md).


## D24 — 29/12/2026

A mesa usa a missão e o catálogo fornecidos por configuração local. A prévia aplica a gramática e o diagnóstico existentes sem registrar tradução. O histórico é uma leitura separada, restrita ao digest e ao escopo da missão.

105/105 testes locais (4 novos); 435/435 na tríade, 12 novos e três verificações D0. POSIX: modelos reais com 3 critérios, 3 traduções, 3 recibos, 3 reservas, pausa após primeiro recibo, retomada no host, sem reexecução. Windows: nove abas e controles reais exercitados, sem erro de callback; mesmos resultados. Prévia não persistida, lookup não executou, revisão obsoleta recusada, arquivos intactos. Não houve captura de tela nem validação visual no PC do usuário.

A gramática de prévia não aplica aliases aprendidos; aprendizado, resolução explícita de referências, ajustes semânticos e emissão persistida permanecem no fluxo D23. Catálogo declarado não comprova disponibilidade online.

Sem alteração de schema, nova capacidade RPC, instalação, homologação ou merge. Próximo D25: integração de host em ambiente de teste, reaproveitando autorizações e fábrica de serviço existentes. [Word](ARQUITETURA-D24.docx), [telas](TELAS-D24.md), [lógica](ARQUITETURA-LOGICA-D24.md), [evidência](VERIFICACAO-D24.md).
## D25 — entrega confirmada do Gerente

0.1.0-d25.candidate.1, 29/12/2026. A ficha do BIM não se torna um comando do Executor. Na bancada, o EXEGESE diagnostica a missão tipada e produz prévia sem efeito antes de o host registrar e aprovar a proposta. Após o ÍMPETO admitir o evento associado à missão, o intérprete converte o critério em contrato tipado compatível com o catálogo medido. Não recebe autoridade do texto do Gerente.

POSIX: três critérios, três traduções, três recibos, três reservas; pausa após o primeiro recibo, retomada na mesma ativação, arquivos intactos. Sete testes D25 aprovados. Regressão: 442/442 testes (ÍMPETO 205, EXEGESE 105, Executor 132). Windows D25: aprovado (CI 52609693908, job 162796436798; mesmos três recibos e retomada). Código novo somente no ÍMPETO; EXEGESE e Executor permanecem com os motores D24 testados. Ensaio isolado com a função real montar_pedido e serialização Markdown do BIM fixadas por commit/blob. Modelo, normalização e descoberta de projeto isolados; nenhuma fila real, voz, Ollama, instalação ou homologação. O host confiável tem de associar explicitamente uma missão pré-aprovada ao pedido e confirmar a revisão completa. O identificador da fonte e o digest não autenticam um host remoto.

Próximo: ligação à confirmação real do BIM, sem fila duplicada; CAIN somente após validar o host.
## D26 — confirmação vinculada do Gerente

0.1.0-d26.candidate.1, 29/12/2026. A ficha do Gerente e o comando falado não criam autorização ou capacidade. No provisionamento, EXEGESE diagnostica a missão e produz prévia tipada sem efeito; o operador aprova a proposta. A confirmação no BIM libera apenas o evento dessa mesma missão. Depois de admitida uma tarefa, o intérprete faz a tradução usando o contrato e o catálogo medido existentes. Sem alteração no motor EXEGESE nesta rodada.

448/448 testes locais (211 ÍMPETO, 105 EXEGESE, 132 Executor; seis novos). POSIX: confirmação real por texto no Gerente BIM candidato, três interpretações, três recibos, três reservas, pausa e retomada explícita sem reexecução, arquivos intactos. Cinco repetições D23 de revogação durante execução aprovadas. Windows D26: aprovado (CI 52623848815); cinco repetições D23 aprovadas. D22/D23/D25 Windows aprovadas nesta execução. A causa da falha D23 anterior não foi isolada.

Configuração local explícita; sessão fixa uma ficha e uma missão aprovada somente leitura. Não há seleção de missão por voz, autenticação do locutor, novo motor, instalação automática ou alteração da fila legada. A revisão completa retorna nos dados da conversa; não houve nova tela, teste de microfone ou ativação no PC do usuário.

Código testado: ÍMPETO `81e457b33e16555cd6af5d4b15b69847784cf64b`; BIM `cd13ac2ff1d264542b6c9f92df2fb2ae3e70a26b`; EXEGESE `5d1489bfecd0cce462cc25662de971194d08bbee`; Executor `2dd3ddf7a239d3dab62a7f2ad6c416fa671e4fbd`. [Candidato BIM](https://github.com/douglascorreacavasso/BIM---o-Jarvis/pull/3); [CI Windows D26](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848815).

Próximo: proposta criativa CAIN sem ampliação automática de autorização; validação do bootstrap local BIM.

## D27 — Interpretação após replanejamento

0.1.0-d27.candidate.1, 29/12/2026. O EXEGESE não recebe a resposta do CAIN como comando. A ordenação é reduzida pelo ÍMPETO a uma tarefa de contagem de linhas, com dependência da listagem comprovada. O contrato tipado e os verificadores existentes são preservados.

O serviço D12 aceita CAIN somente mediante configuração local aprovada e imutável: porta em loopback, ID de instância, modelo e timeout. O perfil fica incluído na revisão D26. A primeira onda usa a ordenação determinística; depois de uma onda sem alvo, o ÍMPETO pode consultar o CAIN apenas se restarem pelo menos duas alternativas elegíveis. A resposta deve ser uma permutação exata dos índices, sem novos candidatos. O journal já existente registra a decisão e o hash da ordenação; recusa mantém a ordem anterior. Não há alteração de autorização, efeitos ou schemas.

Ensaio integrado Linux e Windows HTTP D27 aprovado: CI 52641888118. No Linux, cinco missões de fixture, 19 traduções, recibos e reservas: proposta válida 3, inválida/instância divergente/ocupado/desligado 4 cada. Pausa e retomada da primeira no mesmo evento, sem reexecução. Windows testou somente o HTTP real, aceitação e recusas, não missão dinâmica. O servidor CAIN v0.6.12 é real; somente o modelo Ollama foi simulado. Memória e arquivos de fixture intactos.

456/456 testes locais aprovados (219 ÍMPETO, 105 EXEGESE, 132 Executor); 14 focais aprovados três vezes após correção.

Contenção observada em status do Gerente após admissão (SQLite bloqueado): somente a observação é repetida por até cerca de 2 s; a conexão da carteira espera até 2 s por bloqueio transitório. BEGIN IMMEDIATE, leases, quotas e reservas não mudaram; nenhum reenvio de sinal. Diagnóstico D23 registra estados e motivos na bancada sem tolerar falhas.

D23 Windows falhou inicialmente em signal_pause_resume (52641887984); diagnóstico acrescentado e nova rodada 52646845207 aprovada. Após correção final, Windows D22 (52646992355), D23 (52646992293) e D26 (52646992302) aprovados, com cinco repetições da revogação. D25 (52646845261) aprovado na rodada intermediária. A causa específica da falha D23 anterior permanece não isolada.

O CAIN recebe nomes relativos elegíveis, hash e critério tipado de linhas; não conteúdo, caminhos absolutos, credenciais ou texto do usuário. O ID de instância é correlação local, não autenticação. Timeout HTTP de inatividade de até 20 s, não garantia de prazo total; prazo e lease da missão são revalidados antes da materialização. A sugestão não demonstra criatividade generalizada. O perfil Windows D21 não oferece listagem dinâmica / dependências; não há fallback automático. O bootstrap no BIM instalado, o Ollama real e a homologação permanecem pendentes.

Código D27 integrado: ÍMPETO `a2a6095c1b2bda136a4e82ecc745ef0219469e14`, EXEGESE `0363a2aa0741ff863a2ef3d8fb3c1b16cb58b0de`, Executor `a3692370192fcf86b0f421dc446fa1cacf390dee`, CAIN `98346ff39b085ac3a330559a832c376478271951`. Correção de contenção/testes: ÍMPETO `d8bdbe09bc0b23b3daebd35f0d58e588f8993804`. [CI D27](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52641888118).

D28: fechar a lacuna de listagem dinâmica e dependências no adaptador Windows nativo, sem relaxar identidade da raiz, vínculos e recibos; depois validar bootstrap do BIM e modelo real.

## D28 — Contrato portátil para busca dinâmica

0.1.0-d28.candidate.1, 29/12/2026. A tradução D28 reaproveita os contratos tipados existentes: EXEGESE verifica catálogo, escopo, argumentos e dependência sem inferir capacidade a partir do sistema operacional. O perfil do Executor é uma escolha de configuração local, não uma instrução interpretada.

O perfil Windows dinâmico D28 é selecionado explicitamente em configuração local vinculada à missão e à identidade NTFS da raiz, com windows_candidate.profile = "dynamic-d28", approved = true e root_identity = [volume, índice]. O perfil D21 continua estático e não aceita missão dinâmica. Sem fallback automático e sem ampliação de efeitos: somente leitura, um critério de busca, files.list + capacidade correspondente (line_count, text_count ou sha256). O catálogo deriva da configuração local e não de instruções remotas.

CI Executor Windows D28 52648846054: três buscas reais NTFS (linhas, literal, SHA-256), seis recibos com consulta e replay preservados; recusas antes do predecessor e para nomes não listados. Symlink realmente criado e excluído, hardlinks excluídos, excesso de entradas e identidade divergente recusados. D21 estático aprovado, oito recibos, também no CI 52648845944. Arquivos de fixture intactos.

469/469 testes locais aprovados: 219 ÍMPETO, 105 EXEGESE, 145 Executor (13 novos D28).

CI Windows integrado D28 52648998169: cinco missões concluídas, 19 traduções, 19 recibos e 19 reservas. Proposta válida: 3 etapas, demais: 4. Pausa/retomada sem nova ativação; servidor HTTP CAIN real, Ollama simulado.

CI regressão D27 52648997897 aprovado no Linux e no transporte Windows. D21 Windows também aprovado em 52648845944. D28 não altera lógica do ÍMPETO ou EXEGESE; estende a bancada integrada e perfil do Executor.

A listagem não é um snapshot atômico e não fixa a identidade de cada arquivo entre tarefas: os nomes comprovados são reabertos e revalidados na execução. Prazo cooperativo entre chamadas síncronas; não é cancelamento de I/O de kernel. Somente raiz única em disco fixo NTFS, nomes simples ASCII e leitura até 1 MiB, sem recursão, sem escrita, sem shell ou acesso a outro SO. Ollama real, bootstrap BIM instalado, macOS e homologação continuam pendentes.

Executor código candidato `0fbe170d9f2fbb1caa74537f67f2eae8294d8ae4`; ÍMPETO bancada `74e793251ca602edef0d67dc782e6d7572f05ee7`; EXEGESE contrato inalterado `85a42119e7726d812fea6f715109df05084db920`; CAIN inalterado `98346ff39b085ac3a330559a832c376478271951`. [CI Executor D28](https://github.com/douglascorreacavasso/EXECUTOR-UNIVERSAL/actions/runs/52648846054); [CI tríade D28](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52648998169); [CI D27 regressão](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52648997897).

D29: validar provisionamento do host BIM e do CAIN com modelo Ollama real em ambiente local autorizado, mantendo as fronteiras da tríade e os perfis por capacidade. Não instalar nem ativar automaticamente.
