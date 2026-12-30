# Verificação D24 — EXEGESE

105/105 testes locais (4 novos); 435/435 na tríade, 12 novos e três verificações D0. POSIX: modelos reais com 3 critérios, 3 traduções, 3 recibos, 3 reservas, pausa após primeiro recibo, retomada no host, sem reexecução. Windows: nove abas e controles reais exercitados, sem erro de callback; mesmos resultados. Prévia não persistida, lookup não executou, revisão obsoleta recusada, arquivos intactos. Não houve captura de tela nem validação visual no PC do usuário.

Testes novos: Prévia/diagnóstico não criam journal; instrução ambígua e capacidade fora da missão recusadas; histórico de outro escopo omitido; adulteração de escopo recusada.

Código testado: ÍMPETO `5678a8bb0504fdda1692e02977bdb0f49094c900`, EXEGESE `d856f22925ef8181c1c34f1fe995cf0f5c41fbc6`, Executor `48029f07d9440ed2e5b003162fe70581291bb62a`. [CI Windows D24](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596980031), job 162752759977. [Regressão D23 Windows](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979792) aprovada; oito recibos no cenário de pausa/retomada e 15 no conjunto de quatro cenários. [Regressão D22](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52596979886) aprovada: 8 recibos, 10 ticks, recuperação por lookup.

Com os três repositórios candidatos lado a lado e dependências instaladas:

```powershell
python IMPETO/exemplos/triade_d24_lab.py --allow-lab --profile windows --ui
```

Em POSIX, selecionar --profile posix sem --ui quando não houver servidor gráfico. O runner Windows criou janelas Tk e verificou controles mapeados e estado real. Não houve captura de pixels. A retomada foi feita pelo host, não pela tela.
