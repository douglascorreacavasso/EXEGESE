# Perfil operacional D3 — descoberta delimitada e propostas verificáveis

Extensão sem alteração dos JSON Schemas 1.0.0 ou do manifesto. Mantêm-se os perfis D1/D2 e os três bancos SQLite independentes.

## Meta composta: files.locate_sha256

Um único critério de missão com arguments={"sha256":"<64 hex minúsculos>","max_candidates":N}, N=1..49, max_tasks >= 1+N. Requer files.list e files.sha256 autorizadas como read_only. Não usa sidecar externo de prioridade/dependência nessa missão dinâmica.

1. ÍMPETO registra somente task-001 (listagem, máximo de 50 entradas da raiz autorizada) e estado discovering. Resultado de listagem não comprova o objetivo final.
2. Após conferência de recibo/evidência, deriva nomes simples elegíveis (ASCII, começa com alfanumérico, até 80 caracteres), ordena e limita a N.
3. Persiste em transação candidatos task-002.. e dependências do seed. Executor exige o recibo local real do seed e nome presente na evidência; rejeita comando fora do conjunto de IDs, capacidade ou dependência admitidos. Propostas externas não escolhem autorização.
4. Cada digest é observado, recebido e validado. O alvo só é localizado quando o hash conferido é igual ao objetivo. Se não, continua. Falha de uma alternativa não impede outra independente; caso suma, a leitura falha e a próxima segue.
5. Quando encontra, marca tarefas ainda pendentes skipped, guarda found_task/found_path e fase matched. Retoma expansão após interrupção usando o journal e o plano persistido. Se esgotar orçamento, nomes ou alternativas, fecha incompleta — não prova inexistência absoluta.

## Porta opcional para propostas

`Impeto.run(..., proposer=callback)`: recebe tuple de nomes elegíveis, retorna list que deve ser uma permutação integral dos mesmos. Lista com nome não observado, duplicata, omissão, tipo inválido ou exceção é descartada; ordem determinística como fallback. Só recebe nomes previamente observados, não conteúdos/credenciais. Callback local confiável, opt-in, sem chamadas de rede originadas pelo ÍMPETO. O resultado é apenas uma proposta de ordenação; nenhum shell, escrita, novo caminho ou ampliação do escopo.

O teste com callback controlado coloca b.txt em primeiro; listagem + uma leitura (2 recibos) em vez de listagem + duas leituras (3 recibos). É um caso sintético pareado escolhido, não ganho de CAIN nem benchmark geral. Não realiza treinamento, incorporação automática de código nem transferência de dados entre programas.

## Gramática D3 e capacidade nova

- Alias inequívocos: "liste arquivos", "Calcule o SHA-256 de NOME", "Verifique o tamanho de NOME"; verbos insensíveis a maiúsculas/minúsculas, nome preservado.
- "contar ocorrências de "TEXTO" em NOME" ou "conte as ocorrências de "TEXTO" em NOME" -> files.text_count 1.0.0; inputs {path,needle}; literal imprimível não vazio de 1–80 caracteres, sem aspas internas. Critério files.text_count.at_least com arguments {path,needle,min_count}, min_count entre 1 e 1 MiB.
- Executor usa arquivo regular UTF-8 até 1 MiB, contagem literal case-sensitive não sobreposta, sem regex. Evidência {path,matches,bytes,sha256}, sem conteúdo bruto. UTF-8 inválido/NUL recusados e observação dupla.
- Frase ambígua gera ClarificationRequired (subclasse de ValueError) com exemplos, sem comando. Não se trata de NLU aberta.
- Catálogo e política independentes; cada comando tipado conserva versão 1.0.0, pré/pós-condições D2. Os quatro tipos continuam read_only.

## Plataforma e limites

Sonda platform_profile identifica requisitos POSIX (descritor, nofollow, diretório, scandir por descritor). Se não existirem, não expõe capacidades. D3 não implementa Windows; simulação da variável de plataforma testa recusa, não funcionamento real. Windows precisa de handle aberto relativo seguro, validação de reparse points/links e identidade da raiz, limits e recibos; execução sem privilégio elevado, testes reais com junctions e mudança concorrente antes de declarar suporte. Sem acesso físico, APIs externas, execução arbitrária ou aprendizado neural.

Lease local/checagens cooperativas do D2, callbacks locais confiáveis. Busca restrita à raiz e nomes simples; sem recursão, lista limitada e candidata histórica. Dados modificados depois da observação não são cobertos pelo recibo histórico. Pode fechar incompleta mesmo se alvo existir fora dos candidatos. Sem cancelamento de I/O em curso nem garantias de tempo rígido/distribuição.
