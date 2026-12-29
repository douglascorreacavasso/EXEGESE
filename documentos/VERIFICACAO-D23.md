# Verificação D23 — EXEGESE — interpretação sob eventos autorizados

29/12/2026. Candidato 0.1.0-d23.candidate.1.

**101/101 (suíte D22 preservada).** 423/423 testes locais (416 anteriores + 7 novos no ÍMPETO; quatro casos reproduziram falhas na D22), três verificações D0. POSIX: quatro cenários, 17 critérios autorizados, 15 recibos e traduções, 15 reservas, duas tarefas canceladas, zero reexecução. CI Windows 52585636131 aprovada, mesmos quatro cenários. Regressão do ensaio D22 no Windows aprovada: 8 recibos, 10 ticks, recuperação por consulta sem reexecução.

## Reprodução

Com os três candidatos lado a lado:

```powershell
python -m pip install -r IMPETO/testes/requirements.txt
python IMPETO/exemplos/triade_d23_lab.py --allow-lab --profile windows
```

Em POSIX, selecionar `--profile posix`. A bancada não instala serviço nem toca arquivo do usuário.

| Evento | Resultado |
|---|---|
| Sinal / pausa | 8 recibos, 8 reservas e 8 polls. Sinal duplicado ignorado; painel para após 1; retomada autorizada da mesma ativação conclui 8; fila terminal fechada. |
| Relógio | 3 recibos, 3 reservas. Sem execução antes de not_before; evento clock-once único; número de polls depende do relógio. |
| Revogação | 1 reserva já admitida; nenhuma reserva nova sob regra revogada. Dois eventos revogados; nova regra aprovada conclui os 2 restantes, total 3. |
| Cancelamento | 1 recibo verificado preservado; 2 tarefas canceladas; evento fechado sem despacho adicional. |

[CI Windows D23](https://github.com/douglascorreacavasso/-MPETO/actions/runs/52585636131), commit ÍMPETO `125b83147719b3c83f4ce85ad28a641c7c263bf9`, EXEGESE `3e673aeb1e44ba7d2188605eb0655da645235c5c` e Executor `72f6e0a68236e285b4d52f2b8eacba8b4c224cdb`. Código dos pares fixados no workflow.

Revogar impede reservas seguintes, não interrompe o quantum já admitido nem cancela a missão. Cancelar é comando cooperativo separado. Uma reserva pendente ou proprietário presente impede fechamento automático. Não há homologação de produção, GUI funcional, macOS ou BIM/CAIN/Gerente; testes não equivalem a tolerância a falha elétrica/concorrência arbitrária.
