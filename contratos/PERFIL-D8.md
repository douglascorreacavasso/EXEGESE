# Perfil D8 — orçamento persistente, compilação de objetivos e métricas agregadas

Schemas D0 1.0.0 e wire D4 preservados. Os recursos D8 são opcionais e não ampliam as autorizações da missão.

## ÍMPETO
- Portfolio.register(..., policy={"max_steps": N, "weights": [w1,...]}) é opt-in e imutável desde o registro: N inteiro 1..8192, pesos inteiros 1..8, um por missão da lista. Carteiras D7 sem política continuam round-robin. Política já registrada não é removida ao omitir o parâmetro. Não altera carteira D7 existente.
- Admissão ponderada: selecionar missão não terminal e não adiada com menor (passos reservados da missão + 1) / peso, usando frações exatas; empate segue cursor round-robin. Quantum 1..8 truncado ao saldo. Não garante proporção exata em carteiras finitas ou com quantum maior. Cada missão mantém seus limites e verificadores.
- Reserva é inserida em SQLite e confirmada junto do cursor antes de chamar serviços; uma reserva pendente por carteira. Soma de todos os passos reservados (inclusive falha, adiamento ou abandono) nunca excede N, não há reembolso. Contabiliza teto de passos do motor dentro desta carteira, não CPU/RAM, I/O, prazo global, processos externos, nem trabalho anterior ou executado por outra carteira. A execução continua sequencial.
- Se serviço indisponível, reserva fica deferred e missão adiada uma vez por ativação. Retorno do motor marca settled (não significa sucesso do objetivo). Exceção inesperada deixa reserved; carteira fica paused e nova ativação recusa. recover_budget(id, reservation_id, confirmed_stopped=True) exige confirmação local de encerramento do processo anterior e ausência de lease ativa; marca abandoned, mantém consumo; depois resume=True. Nenhuma reexecução automática de reserva incerta. Não é transação distribuída nem proteção contra o operador que mentir sobre o encerramento.
- Relatório budget: teto, reserva total, saldo, exhausted, alocação por chave/peso e reserva pendente. Esgotado com objetivo pendente é paused, não completed.
- Critério files.text_stats.at_least {path,min_words,min_lines}: ambos mínimos inteiros 1..1048576 devem ser comprovados; evidência path, words, lines, chars, bytes e sha256 verificadas independentemente.
- ExperienceBook.portfolio_replanner(impeto,provider) integra feedback verificado e fornecedor opcional ao replan_for por missão. Capta onda anterior antes de reordenar cauda, preserva fallback por permutação D7; capture da missão final é explícito. Pode conectar CainProvider opt-in D6; teste D8 usa fornecedor determinístico de envelope, não modelo real.

## EXEGESE
- preview_objective(mission,list_first=False) compila 1..16 critérios estáticos conhecidos em prévia de DAG, respeitando orçamento e catálogo. Texto livre objective é dado, não é fonte de autoridade; critérios dinâmicos/desconhecidos/entradas ou mínimos inválidos são recusados integralmente.
- IDs task-001.. em ordem dos critérios; sem dependência por padrão. list_first=True exige exatamente uma listagem explícita e propõe dependência dela para os demais passos. Nenhum passo extra nem execução. Reaproveita preview_dag D7; aprovação/gate de critérios do ÍMPETO continuam obrigatórios.
- Worker: translate com {mode:"objective",list_first:bool}; cliente compara missão/escopo, IDs e dependências conforme política. Resposta {commands:[...]}. Gramática "medir texto de NOME" (files.text_stats v1.0.0 read_only).

## Executor
- Sétima capacidade files.text_stats: buffer UTF-8 estrito de arquivo regular, sem NUL, links/hardlinks, teto 1 MiB; métricas linhas LF (inclui última linha sem LF), palavras por whitespace Unicode, caracteres por len de texto decodificado, bytes e SHA-256. Duas observações compatíveis, recibo e idempotência. Sem retornar conteúdo.
- Núcleo portátil text_metrics.measure_text recebe bytes já autorizados, sem I/O; reaproveitado pelas quatro operações textuais (contagem literal, palavras, linhas, métricas). Adaptador POSIX 1.6.0, sem mudança dos contratos anteriores.
- windows_preflight.safe_basename / preflight: política sintática conservadora para nomes simples ASCII, rejeita nomes reservados DOS, ponto final, caminhos, ADS, colisões case-insensitive, e lista acima de 50. Sem abrir arquivos, sem habilitar catálogo, nunca comprova identidade de raiz, links ou reparse points. É preparação para adaptador Windows, não implementação de I/O nativo ou homologação.

## Validação
181 testes funcionais locais (20 novos; 46 EXEGESE, 47 Executor, 88 integração) e três regressões D0. Linux, Python 3.12.16, fixtures e workers reais. CAIN/Ollama, BIM, PC físico, Windows, CI remoto e operação com escrita ainda pendentes. Candidatos, sem merge; Word com seis desenhos (três documentos) e fontes DOT preservadas.
