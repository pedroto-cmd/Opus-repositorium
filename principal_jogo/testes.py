#anotação:
# Exemplo de variáveis de estado do seu jogo
sala_atual = "Sala de Estar"
inventario = [9]  # Supondo que o jogador já pegou o item de id 9 (ponteiro)

def usar_item(item_id, alvo_id):
    # Verifica se está tentando usar o ponteiro (9) no relógio (8)
    if item_id == 9 and alvo_id == 8:
        # 1. Verifica se o jogador tem o ponteiro
        if 9 not in inventario:
            print("Você não tem o ponteiro com você.")
            return

        # 2. Verifica se o relógio está na mesma sala que o jogador
        if itens[8]["sala"] != sala_atual:
            print("Não há nenhum relógio aqui.")
            return

        # 3. Verifica se já não foi consertado
        if itens[8]["consertado"]:
            print("O relógio já está funcionando!")
            return

        # Realiza o conserto
        itens[8]["consertado"] = True
        itens[8]["descricao"] = "O relógio antigo agora funciona perfeitamente e marca a hora certa."
        inventario.remove(9)  # Remove o ponteiro do inventário, pois foi encaixado
        print("Você encaixou o ponteiro no relógio! Ele começou a fazer tic-tac.")
    else:
        print("Não é possível fazer isso.")