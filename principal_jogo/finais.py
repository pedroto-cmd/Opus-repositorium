finais = {
    1: "FINAL A - morreu pro diabo",
    2: "FINAL B - morreu pro velho",
    3: "FINAL C - morreu pro jovem"
}

def final(sala_atual):            
    if sala_atual in finais:      
        print(finais[sala_atual]) 