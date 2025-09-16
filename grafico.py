#visualização em gráfico
#por Murilo Röedel

import numpy as np
import matplotlib.pyplot as plt
#calculos
x_vals = np.linspace(-5, 5, 100) # De -5 a 5, com 100 pontos
y1 = 5 - 2 * x_vals
y2 = (3 * x_vals - 4) / 2
plt.plot(x_vals, y1, label='y = 5 - 2x')
plt.plot(x_vals, y2, label='y = (3x - 4) / 2')
solucao = np.linalg.solve(np.array([[2, 1], [3, -2]]), np.array([5, 4]))
plt.scatter(solucao[0], solucao[1], color='red', s=100, zorder=5, label=f'Solução: ({solucao[0]}, {solucao[1]})')
#elementos visuais
plt.xlabel('Eixo X')
plt.ylabel('Eixo Y')
plt.title('Solução de um Sistema de Equações Lineares')
plt.axvline(0, color='black', linewidth=0.5) # Eixo Y
plt.axhline(0, color='black', linewidth=0.5) # Eixo X
plt.grid(True)
plt.legend()
plt.show()  