# EXEGESE — Prévia e interpretação vinculadas

29/12/2026. Candidato 0.1.0-d26.candidate.1.

A ficha do Gerente e o comando falado não criam autorização ou capacidade. No provisionamento, EXEGESE diagnostica a missão e produz prévia tipada sem efeito; o operador aprova a proposta. A confirmação no BIM libera apenas o evento dessa mesma missão. Depois de admitida uma tarefa, o intérprete faz a tradução usando o contrato e o catálogo medido existentes. Sem alteração no motor EXEGESE nesta rodada.

| Fronteira | Regra |
|---|---|
| Entrada | Critérios da missão e catálogo de capacidades medido. |
| Preparação | Diagnóstico e prévia antes do registro aprovado. |
| Autorização | BIM confirma a revisão do host; não passa texto como comando. |
| Tradução | Após reserva pelo ÍMPETO: tarefa, dependências e contrato tipado. |
| Evidência | Interpretação no journal EXEGESE; sem reexecução na retomada. |

![Fluxo lógico](diagramas/D26-logica.png)

![Integração](diagramas/D26-integracao.png)

448/448 testes locais (211 ÍMPETO, 105 EXEGESE, 132 Executor; seis novos). POSIX: confirmação real por texto no Gerente BIM candidato, três interpretações, três recibos, três reservas, pausa e retomada explícita sem reexecução, arquivos intactos. Cinco repetições D23 de revogação durante execução aprovadas. Windows D26: aprovado (CI 52623848815); cinco repetições D23 aprovadas. D22/D23/D25 Windows aprovadas nesta execução. A causa da falha D23 anterior não foi isolada.

Configuração local explícita; sessão fixa uma ficha e uma missão aprovada somente leitura. Não há seleção de missão por voz, autenticação do locutor, novo motor, instalação automática ou alteração da fila legada. A revisão completa retorna nos dados da conversa; não houve nova tela, teste de microfone ou ativação no PC do usuário.

Código testado: ÍMPETO `81e457b33e16555cd6af5d4b15b69847784cf64b`; BIM `cd13ac2ff1d264542b6c9f92df2fb2ae3e70a26b`; EXEGESE `5d1489bfecd0cce462cc25662de971194d08bbee`; Executor `2dd3ddf7a239d3dab62a7f2ad6c416fa671e4fbd`. [Candidato BIM](https://github.com/douglascorreacavasso/BIM---o-Jarvis/pull/3); [CI Windows D26](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52623848815).
