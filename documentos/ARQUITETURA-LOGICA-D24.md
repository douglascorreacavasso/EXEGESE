# EXEGESE — Mesa desktop de interpretação

29/12/2026. Candidato 0.1.0-d24.candidate.1.

A mesa usa a missão e o catálogo fornecidos por configuração local. A prévia aplica a gramática e o diagnóstico existentes sem registrar tradução. O histórico é uma leitura separada, restrita ao digest e ao escopo da missão.

| Regra | Decisão |
|---|---|
| Prévia | interpret produz contrato tipado, não Interpreter.translate persistente. |
| Catálogo | Interseção da missão com catálogo declarado de configuração; não concede capacidade. |
| Histórico | Abrir modo somente leitura; verificar schema, digest, escopo e identidade. |
| Falha | Apagar contrato anterior quando a entrada mudou ou a prévia falhou. |

![Fluxo D24](diagramas/D24-logica.png)

O módulo desktop.py separa o modelo consumido pela interface de Tk/ttk. desktop_ui.py usa fila e thread de trabalho para manter a janela responsiva; nenhuma regra de domínio reside no widget. A janela não inicia execução ao fechar; falhas limpam dados/controles correspondentes.

A gramática de prévia não aplica aliases aprendidos; aprendizado, resolução explícita de referências, ajustes semânticos e emissão persistida permanecem no fluxo D23. Catálogo declarado não comprova disponibilidade online.

Código testado: ÍMPETO `5678a8bb0504fdda1692e02977bdb0f49094c900`, EXEGESE `d856f22925ef8181c1c34f1fe995cf0f5c41fbc6`, Executor `48029f07d9440ed2e5b003162fe70581291bb62a`. [CI Windows D24](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596980031), job 162752759977. [Regressão D23 Windows](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979792) aprovada; oito recibos no cenário de pausa/retomada e 15 no conjunto de quatro cenários. [Regressão D22](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979886) aprovada: 8 recibos, 10 ticks, recuperação por lookup.
