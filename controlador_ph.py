#código para controle de ph
#por Murilo Röedel


import random
import time

# Parâmetros do sistema
ph_desejado = 8.5
tolerancia = 0.2
incremento_acido = 0.1 # Valor de ajuste do ácido
tempo_leitura = 2     # Simula a leitura do sensor a cada 2 segundos

def ler_ph_simulado():
    """Simula a leitura de um sensor de pH."""
    # O valor inicial do pH pode variar
    return random.uniform(7.0, 9.5)

def ajustar_ph(ph_atual):
    """
    Simula o sistema de controle ajustando o pH.
    Adiciona ácido se o pH estiver alto.
    """
    if ph_atual > ph_desejado + tolerancia:
        print(f"Alerta: pH atual ({ph_atual:.2f}) está muito alto.")
        print("Ajustando... Adicionando ácido para reduzir o pH.")
        return ph_atual - incremento_acido
    elif ph_atual < ph_desejado - tolerancia:
        print(f"Alerta: pH atual ({ph_atual:.2f}) está muito baixo.")
        print("Ajustando... O processo requer ajuste manual ou uma base para aumentar o pH.")
        return ph_atual
    else:
        print(f"pH atual ({ph_atual:.2f}) dentro do intervalo aceitável.")
        return ph_atual

def simular_producao():
    """Simula o ciclo de produção e controle."""
    print("Iniciando simulação de produção de detergente...")
    ph_atual = ler_ph_simulado()
    
    for i in range(5):
        print(f"\n--- Ciclo {i+1} ---")
        ph_atual = ajustar_ph(ph_atual)
        print(f"pH após ajuste: {ph_atual:.2f}")
        time.sleep(tempo_leitura) # Espera para a próxima leitura

    print("\nSimulação concluída.")
    
# Executa a simulação
simular_producao()