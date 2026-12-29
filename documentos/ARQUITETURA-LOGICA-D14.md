# EXEGESE — arquitetura lógica D14

**D14-design.1, 28/12/2026** — projeto documental. Runtime preservado: `0.1.0-d13.candidate.1`.

[Documento Word com diagramas e telas](ARQUITETURA-D14.docx) | [Telas](TELAS-D14.md)

## Papel e limites
EXEGESE é a ponte semântica entre o que a pessoa ou o ÍMPETO pede e o que o Executor consegue realizar. Sua responsabilidade é converter a intenção em uma especificação inequívoca, tipada e verificável, ou devolver diagnóstico. Não é executante nem gestor dos objetivos.
| Elemento | Regra de funcionamento |
|---|---|
| Entrada | Missão, tarefa, frase original, escopo, dependências, catálogo e possíveis provas de referência. |
| Saída | Comando canônico versionado, preview de proposta/DAG, ou dúvida com campos faltantes. Não gera permissão. |
| Estado D13 | Gramática PT-BR determinística com sete operações somente leitura, referências de lista e conteúdo, aliases confirmados, worker local JSON. |
| Arquitetura-alvo (proposta) | Análise semântica mais geral, com representação intermediária de intenção e papéis. Modelos leves opcionais propõem interpretação; regras tipadas validam. |
D13 não possui modelo neural semântico geral treinado. Um LLM local pode vir a ser um candidato de análise, jamais o compilador soberano.
```mermaid
flowchart TB
  a["Texto + missão + catálogo"]
  b["Entrada e gramática<br/>intenção / parâmetros"]
  c["Resolução e diagnóstico<br/>referências + autorização"]
  d["Compilador de contrato<br/>validação + identidade"]
  e["Comando ou esclarecimento"]
  f["SQLite isolado<br/>interpretação e aliases"]
  a --> b
  b --> c
  c -->|se inequívoco| d
  c -->|se faltar| e
  d --> e
  d -->|registrar| f
  f -->|aliases aprovados| b
```
[Fonte DOT](diagramas/D14-logica-01.dot)
## Integração lógica da tríade
A função do interpretador termina antes de executar. O recibo pode fundamentar referência ou aprendizado posterior, mas nunca ampliar a autorização.
| Elemento | Regra de funcionamento |
|---|---|
| Objetivo e missão | BIM, pessoa ou Gerente origina a necessidade; ÍMPETO registra critérios, escopo, orçamento, autorização e dependências. Não confundir objetivo com comando. |
| Tarefa e contrato | ÍMPETO solicita tradução; EXEGESE entrega comando tipado ou diagnóstico. ÍMPETO confere correspondência com seu plano; só então envia ao Executor. |
| Efeito e evidência | Executor verifica autoridade local, executa e retorna recibo associado ao comando; ÍMPETO compara o recibo e a evidência com o critério final. |
| CAIN e modelos locais | Alternativas ou candidatos são sugestões. Sem ampliar lista, escopo, efeito, permissões ou orçamento. Não existe dependência obrigatória de modelo local neste candidato. |
| Persistência | Memórias e bancos separados por função e escopo. Identificadores e hashes correlacionam missão, tarefa, comando e recibo; reinício reconstitui a partir do journal, não do discurso. |
D13: integração por processos locais e envelopes JSON; laboratório Linux/POSIX. BIM, Gerente e CAIN real não homologados. O desenho conceitual não representa conexões externas ativas.
A seta EXEGESE → Executor representa a passagem lógica do comando validado por ÍMPETO, não uma conexão de execução direta entre os dois workers.
```mermaid
flowchart TB
  a["BIM / pessoa / Gerente<br/>Objetivo + autorização"]
  b["ÍMPETO<br/>Missão, DAG, próxima ação"]
  c["EXEGESE<br/>Comando tipado ou dúvida"]
  d["Executor Universal<br/>Política, adaptador, execução"]
  e["Recibo + evidência<br/>correlacionados"]
  f["ÍMPETO<br/>Critério, progresso, próxima ação"]
  g["CAIN<br/>Alternativas — sem autoridade"]
  a -->|objetivo| b
  b -->|tarefa| c
  c -->|contrato via ÍMPETO| d
  c -->|dúvida| b
  d -->|prova| e
  e -->|verificar| f
  f -->|continuar se necessário| b
  g -->|sugestão| b
```
[Fonte DOT](diagramas/D14-logica-02.dot)
## Compilação da intenção em comando
D13 aceita frases reconhecidas por correspondência integral (regex), não por palavras soltas. Uma tradução válida precisa estar simultaneamente na gramática, na missão e no catálogo (quando fornecido).
| Elemento | Regra de funcionamento |
|---|---|
| 1. Normalizar | Validar missão; texto não vazio, imprimível, até 256 caracteres, trim. Reconhecer padrão PT-BR completo e preservar valor de parâmetros. |
| 2. Tipar | Selecionar operação e construir inputs com tipos e limites; nome simples ASCII, literal 1–80 caracteres nos padrões aplicáveis; dependências sem duplicação/autorreferência. |
| 3. Validar | Interseção das operações conhecidas, allowed_capabilities, read_only e catálogo com versão/efeito iguais; falha de autorização não se corrige por confiança. |
| 4. Compilar | Precondição scope.root.authorized; pós-condição e verifier capability.receipt; timeout mínimo de 30 s e limite da missão; hash determinístico do escopo, missão, tarefa, capacidade, inputs e deps. |
| 5. Persistir | Validação do schema, interpretations SQLite. Repetição exata → mesmo comando; mesma tarefa com missão/comando diferente → erro. Worker devolve envelope, sem executar. |
Rastreio: programa/exegese/core.py (interpret, available, Interpreter.translate), protocolo.py, worker.py.
```mermaid
flowchart TB
  a["Frase original + contexto"]
  b["Gramática reconhece?"]
  c["Parâmetros + referência válidos?"]
  d["Capacidade e efeito permitidos?"]
  e["Compilar + schema + hash"]
  f["Comando imutável"]
  g["Diagnóstico / esclarecimento"]
  h["Recusar, não emitir"]
  a --> b
  b -->|sim| c
  b -->|não| g
  c -->|sim| d
  c -->|não| g
  d -->|sim| e
  d -->|não| h
  e -->|válido| f
  e -->|inválido| h
```
[Fonte DOT](diagramas/D14-logica-03.dot)
## Estados semânticos e tabela de decisão
O estado semântico não é uma autorização. A tabela descreve resultados conceituais da análise; D13 materializa retorno, exceção ou preview, e não uma máquina de estados persistida com estes nomes.
| Elemento | Regra de funcionamento |
|---|---|
| Reconhecido e completo | Frase conhecida, campos válidos, versão compatível, política permite: compilar. |
| Incompleto | Campo obrigatório inválido ou ausente: indicar exatamente o que falta; não emitir. |
| Ambíguo | Mais de uma referência ou escolha de semente: apresentar opções, aguardar seleção explícita; não escolher arbitrariamente. |
| Não suportado | Operação ausente do catálogo/gramática: declarar indisponível; não converter para shell nem escolher operação parecida. |
| Negação/condição (alvo) | Manter 'não', 'somente se', unidades e escopo. Ex.: 'não apague arquivo' não é autorização de apagar. Condição sem prova não autoriza despacho. |
| Conflito / revogação | Autoridade ausente, catálogo mudou, referência desatualizada: recusar e revalidar com escopo/catálogo atual. |
Rastreio: objective.py, clarification.py, dag.py, reference.py. A árvore de decisão é uma formalização documental, não novos estados implementados.
```mermaid
flowchart TB
  a["Entrada"]
  b["Intenção reconhecida"]
  c["Campos completos"]
  d["Referência única"]
  e["Política + schema válidos"]
  f["Comando pronto"]
  g["Esclarecer / indisponível"]
  h["Recusado"]
  a --> b
  b -->|sim| c
  b -->|não| g
  c -->|sim| d
  c -->|não| g
  d -->|sim| e
  d -->|não| g
  e -->|sim| f
  e -->|não| h
```
[Fonte DOT](diagramas/D14-logica-04.dot)
## Representação intermediária, referência e memória
A representação semântica-alvo deve preservar a intenção antes da compilação. Esta estrutura é conceitual, não um novo schema nem uma API D14.
| Elemento | Regra de funcionamento |
|---|---|
| Representação proposta | Intenção, polaridade, objeto, ação, campos tipados e unidade, escopo, condição, origem textual, referência a evidência e dependências. Cada slot aponta à origem; ausência não vira valor inventado. |
| Resolução D13 | reference.py usa lista verificada e nome exato/prefixo casefold; resultado único, ambíguo ou ausente. D12 revalida prova em missões distintas; D13 compara SHA e bytes, não identidade física. |
| Plano de comando | Preview de objetivo limitado a critérios existentes, alternativa de semente escolhida explicitamente, validação de DAG. Comando emitido só após aprovação e validação de correspondência pelo ÍMPETO. |
| Memória atual | LearningInterpreter ensina alias exato somente com confirmação explícita e comando/recibo/evidência válidos; escopo isolado, conflito recusado. Nada de treinamento neural automático. |
| Método-alvo | Analisador de candidatos (regras primeiro, modelo local opcional) → slots e evidências → filtro rígido → comparação de candidatos. Empate relevante ou baixa evidência: perguntar; alta confiança não substitui política. |
Critério de qualidade da tradução: preservação de intenção/negação, preenchimento fundamentado, tipos, capacidade/versionamento, ausência de efeitos extras e reprodutibilidade. Avaliar com casos positivos/negativos e traduções equivalentes antes de habilitar método novo.
Rastreio: objective.py, reference.py, content_reference.py, learning.py, dag.py.
## Exemplo de tradução e contrato
Cenário ilustrativo compartilhado: missão de busca por arquivo com ao menos 10 linhas; listagem verificou a.txt, b.txt e c.txt. A tarefa especificada pelo ÍMPETO é 'contar linhas de b.txt'.
| Elemento | Regra de funcionamento |
|---|---|
| Intenção / entidade | Medir quantidade de linhas; entidade b.txt, de referência já selecionada no conjunto observado. Não abrir editor nem modificar o arquivo. |
| Capacidade / parâmetros | files.line_count 1.0.0, inputs = {path: b.txt}; effect_class = read_only. |
| Pré / pós-condições | scope.root.authorized; files.line_count.receipt com os mesmos inputs; verifier = files.line_count.receipt. |
| Vínculo | mission_id, task_id, scope e depends_on = [task-001]; command_id e idempotency_key derivados do hash canônico; timeout limitado. |
| Retorno | Executor devolve 12 linhas com prova; ÍMPETO verifica 12 ≥ 10. EXEGESE interpreta a instrução; não decide que a missão terminou. |
Se a solicitação fosse 'conte as linhas daquele arquivo', sem referência única, retornar opções ou perguntar qual arquivo. Se pedisse apagar, não há capacidade D13 autorizada. O exemplo não representa execução real.
## Critérios de aceite (proposta, não resultados)
| Critério | Condição |
|---|---|
| A1 — responsabilidade | Para cada decisão, identificar se é ÍMPETO, EXEGESE ou Executor. Nenhum componente pode ampliar autorização por interpretação. |
| A2 — prova | Cada critério precisa de evidência correlacionada; falha, incerteza, esgotamento e conclusão permanecem distintos. |
| A3 — continuidade | Reiniciar em fronteira de despacho, consultar estado durável e não repetir efeitos desconhecidos; efeito, escopo e limites permanecem. |
| A4 — interface | Cada controle deve refletir estado real e revisão; sem backend, mostrar indisponível. Toda tela representa dados da fonte indicada, não estimativa verde. |
| A5 — arquitetura antes de expansão | Priorizar as lacunas lógicas registradas nesta especificação, validar casos de decisão e refinamento do contrato existente antes de adicionar capacidades. |
