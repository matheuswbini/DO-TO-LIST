# To-Do List em Python 

Um gerenciador de tarefas simples via linha de comando (CLI), feito em Python puro, sem dependências externas.

## Funcionalidades

- **Adicionar tarefa** — cadastra uma nova tarefa com descrição e ID único.
- **Listar tarefas** — mostra todas as tarefas com status (✔ concluída / x pendente).
- **Concluir tarefa** — marca uma tarefa como concluída pelo ID.
- **Remover tarefa** — remove uma tarefa da lista pelo ID.
- **Sair** — encerra o programa.

## Como executar

Requer apenas Python 3 instalado.

```bash
python do_to_list.py
```

O menu interativo será exibido no terminal, e você escolhe a opção digitando o número correspondente.

## Estrutura do código

- `lista_tarefa`: lista global que guarda as tarefas como dicionários (`descricao`, `situacao`, `id`).
- `proximo_id`: contador global usado para gerar IDs únicos às tarefas.
- Funções principais: `adicionar_tarefa`, `listar_tarefas`, `concluir_tarefa`, `remover_tarefa`.
- Loop principal (`while True`) controla o menu e chama as funções conforme a opção escolhida.

## Licença

Este projeto é livre para uso e modificação.
