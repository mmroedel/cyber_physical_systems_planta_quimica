#Código de integração físico-cibernético
#por Murilo Röedel - Estudante de Engenharia da Computação
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# Parâmetros do sistema do reator
V = 10.0  # Volume do reator (L)
Q = 2.0   # Vazão volumétrica (L/min)
k = 0.5   # Constante de velocidade da reação (min^-1)
C_A0 = 5.0 # Concentração inicial do reagente A na entrada (mol/L)

# Equação diferencial ordinária (EDO)
def reator_cstr(t, C_A):
    """
    EDO que descreve a concentração do reagente A em um Reator de Mistura Completa (CSTR).
    A equação do balanço de massa é: d(C_A)/dt = (Q/V) * (C_A0 - C_A) - k * C_A
    """
    dC_A_dt = (Q/V) * (C_A0 - C_A) - k * C_A
    return dC_A_dt

# Condição inicial: concentração de A no reator no tempo t=0
C_A_inicial = [0.0] 

# Período de tempo para a simulação
tempo_max = 50.0  # Tempo máximo em minutos
intervalo_de_tempo = [0, tempo_max]

# Resolve a EDO
solucao = solve_ivp(reator_cstr, intervalo_de_tempo, C_A_inicial, dense_output=True)

# Pontos de tempo para plotagem
tempos = np.linspace(0, tempo_max, 100)
concentracao_A = solucao.sol(tempos)

# Visualização dos resultados com Matplotlib
plt.figure(figsize=(10, 6))
plt.plot(tempos, concentracao_A.T)
plt.title('Simulação de um Reator de Mistura Completa (CSTR)')
plt.xlabel('Tempo (min)')
plt.ylabel('Concentração de A (mol/L)')
plt.grid(True)
plt.show()