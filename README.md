**Instituição:** Instituto Federal do Ceará (IFCE),
**Disciplina:** Testes e Qualidade de Software,
**Atividade:** Aula 15: TDD, Segurança e Desempenho,
**Aluno:** Mikael Moreira Viana

---

## Etapa 1 — TDD
- Red: ![Red](atividade-black-friday/print-testes/01_red.png)
- Green: ![Green](atividade-black-friday/print-testes/02_green.png)
- Refactor: ![Refactor](atividade-black-friday/print-testes/03_refactor.png)

## Etapa 2 — Testes de segurança

### Resultados da auditoria

| Teste | Resultado esperado | Passou ou falhou? | Risco identificado |
|---|---|---|---|
| 01 — Login com senha incorreta | HTTP 401 |  Passou (401) | Nenhum no comportamento observado. |
| 02 — Consultar pedido sem token | HTTP 401 |  Falhou (200) | qualquer pessoa, sem login, consegue ler pedidos, expondo dados pessoais dos clientes. |
| 03 — Consultar pedido de outro usuário | HTTP 403 (ou 404) |  Falhou (200) | um usuário acessa pedidos de outro apenas trocando o ID na URL, o que vaza dados e viola a LGPD. |
| 04 — Excluir pedido de outro usuário | HTTP 403 |  Passou (403) | Nenhum neste teste. Porém há inconsistência: a exclusão valida o dono do pedido, mas a consulta não. |
| 05 — Acessar área administrativa com usuário comum | HTTP 403 |  Falhou (200) | um usuário comum acessa a listagem de todos os usuários. |

### Dois novos casos de teste de segurança

| Nº | Teste proposto | Resultado esperado | Risco se falhar |
|---|---|---|---|
| 06 | Força bruta no login: enviar 50 tentativas seguidas de login com senha incorreta | Bloqueio temporário da conta ou HTTP 429 (muitas requisições) | Um atacante descobre senhas por tentativa e erro e toma contas de clientes. |
| 07 | Token adulterado ou expirado: chamar GET /pedidos/10 com um token JWT alterado ou vencido | HTTP 401 | Falha na validação de sessão: o atacante usa tokens forjados ou antigos para acessar o sistema. |

## Etapa 3 — Testes de desempenho

### Back-end

**a) Em qual ponto o sistema começa a apresentar indícios de saturação?**

Pelos dados, o sistema começa a sofrer a partir dos 100 usuários simultâneos. Até 50 usuários tudo ia bem: latência baixa e nenhum erro. Com 100, a latência p95 pulou de 150 ms para 420 ms e apareceram os primeiros erros (1%). A vazão também já cresceu menos do que vinha crescendo (de 450 para 700 req/s).

Com 200 usuários a saturação fica evidente: a vazão praticamente parou de crescer (710 req/s), enquanto a latência foi para 1.800 ms e os erros chegaram a 15%. Ou seja, o sistema já não consegue atender mais gente, só fica mais lento. Na prática, o ponto ideal de operação fica entre 50 e 100 usuários.

**b) Por que a vazão diminui com 500 usuários?**

Porque o sistema foi sobrecarregado além do que aguenta e entrou em colapso. Com tanta gente ao mesmo tempo, as filas enchem, as threads e as conexões com o banco de dados se esgotam e muitas requisições estouram o tempo limite (timeout). O servidor gasta energia tentando atender pedidos que acabam falhando, e com 65% de erros, pouca coisa é concluída com sucesso. Por isso a vazão cai de 710 para 320 req/s, mesmo com mais usuários chegando.

**c) Quais possíveis melhorias poderiam ser realizadas?**

- **Ter mais servidores:** dividir o movimento entre vários computadores, e fazer o sistema ligar mais deles automaticamente quando chegar muita gente.
- **Guardar o que se repete:** informações que quase não mudam, como as fotos e a lista de produtos, podem ficar prontas para uso rápido, sem precisar ser buscadas toda vez.
- **Deixar o banco de dados mais rápido:** organizar melhor as informações e corrigir as buscas que demoram, para que as consultas respondam mais depressa.
- **Fazer as tarefas demoradas em segundo plano:** coisas como enviar e-mail e atualizar o estoque podem ser feitas depois, sem deixar o cliente esperando.


### Front-end

**d) Classifique as métricas de desempenho no Mobile.**

| Métrica | Valor | O que é considerado bom | Classificação |
|---|---|---|---|
| Performance (Lighthouse) | 42 | 90 a 100 | Ruim (de 0 a 49) |
| LCP | 5,2 s | até 2,5 s |  Ruim (acima de 4 s) |
| INP | 650 ms | até 200 ms | Ruim (acima de 500 ms) |
| CLS | 0,32 | até 0,1 | Ruim (acima de 0,25) |

No celular, todas as métricas ficaram na faixa ruim. No computador, todas ficaram na faixa boa. Ou seja, o site funciona bem no desktop, mas quem acessa pelo celular (que na Black Friday costuma ser a maioria) tem uma experiência bem pior.

**e) Explique como cada métrica prejudica a experiência do usuário.**

- **LCP (tempo para o conteúdo principal aparecer):** com 5,2 segundos, a pessoa fica esperando diante de uma tela vazia ou incompleta antes de ver o produto ou o banner. Muita gente desiste e sai da página antes de ela carregar.
- **INP (tempo de resposta aos cliques e toques):** com 650 milissegundos, o site demora a reagir. A pessoa toca no botão "Comprar" e parece que nada aconteceu, então toca de novo ou desiste da compra.
- **CLS (quanto a página "pula" enquanto carrega):** com 0,32, os elementos mudam de lugar durante o carregamento. É aquela situação em que você vai clicar em um botão, a página se mexe e você acaba clicando em outra coisa, como o produto errado. Isso causa frustração e pode gerar compras indesejadas.
- **Nota geral do Lighthouse:** com 42, mostra que o site está lento de forma geral no celular. Quanto pior a experiência, menos vendas são concluídas, o que é um grande prejuízo em uma data como a Black Friday.

**f) Lighthouse em um site real de comércio eletrônico**

Site analisado: Mercado Livre (https://www.mercadolivre.com.br/)

**Mobile — Resultado geral**

![Lighthouse Mobile](atividade-black-friday/print-teste-site/mobile/lighthouse_mobile.png)

**Mobile — Métricas**

![Métricas Lighthouse Mobile](atividade-black-friday/print-teste-site/mobile/lighthouse_mobile_metricas.png)

**Desktop — Resultado geral**

![Lighthouse Desktop](atividade-black-friday/print-teste-site/desktop/lighthouse_desktop.png)

**Desktop — Métricas**

![Métricas Lighthouse Desktop](atividade-black-friday/print-teste-site/desktop/lighthouse_desktop_metricas.png)

| Indicador | Mercado Livre (Mobile) | Mercado Livre (Desktop) | Enunciado (Mobile) | Enunciado (Desktop) |
|---|---|---|---|---|
| Performance | 41 | 73 | 42 | 92 |
| LCP | 5,3 s | 1,9 s | 5,2 s | 1,8 s |
| TBT (equivale ao INP) | 1290 ms | 180 ms | 650 ms | 120 ms |
| CLS | 0,009 | 0,001 | 0,32 | 0,05 |

**Comparação:** Comparando os dois, a diferença entre celular e computador é grande (41 contra 73), o que confirma o cenário da atividade: a experiência no celular é bem pior. Mesmo um site grande e conhecido como o Mercado Livre sofre com isso, e o problema principal é o excesso de processamento no celular (TBT alto), não o layout instável.
