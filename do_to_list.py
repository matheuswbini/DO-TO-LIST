lista_tarefa = [] # guarda todas as tarefas como dicionários

proximo_id = 1  # variável global, fora das funções

def adicionar_tarefa(lista_tarefas):
    global proximo_id
    tarefa = {
        "descricao": input("O que essa tarefa vai fazer: "),
        "situacao": False,
        "id": proximo_id
    }
    lista_tarefas.append(tarefa)
    proximo_id += 1

def listar_tarefas(listagem_tarefas):
 if not listagem_tarefas:
  print("Nenhuma tarefa cadastrada.")
  return # sai da função pra não tentar percorrer lista vazia
 for item in listagem_tarefas:
  status = "✔" if item["situacao"] else "x" # troca o simbolo dependendo do status
  print(f"[{status}] {item['id']} - {item['descricao']}")

def concluir_tarefa(lista_tarefa, id):
 for item in lista_tarefa:
     if item["id"] == id: # acha a tarefa certa pelo id
        item["situacao"] = True

def remover_tarefa(lista_tarefa, id):
 for item in lista_tarefa:
     if item["id"] == id:
        lista_tarefa.remove(item)
        return # para o loop assim que remove, pra não continuar mexendo na lista

while True:
    print("\n1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("5 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        adicionar_tarefa(lista_tarefa)
    elif opcao == "2":
        listar_tarefas(lista_tarefa)

    elif opcao == "3":
        id_escolhido = int(input("Digite o ID da tarefa: ")) # converte pra int pq input sempre retorna string
        concluir_tarefa(lista_tarefa, id_escolhido)

    elif opcao == "4":
        id_escolhido = int(input("Digite o ID da tarefa: "))
        remover_tarefa(lista_tarefa, id_escolhido)
       
    elif opcao == "5":
        print("Até mais!")
        break
    else:
        print("Opção inválida.")