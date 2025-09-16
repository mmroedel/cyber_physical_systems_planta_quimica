#Processo de previsão de ph em mistura
# por Murilo Röedel
import numpy as np

# Matriz A (coeficientes)
A = np.array([[2, 1],
              [3, -2]])

# Vetor B (resultados)
B = np.array([5, 4])

# Resolvendo o sistema
x = np.linalg.solve(A, B)

print("O vetor de soluções é:", x)
# Saída esperada: O vetor de soluções é: [2. 1.]

# Verificando a solução
verificacao = A @ x  # ou np.dot(A, x)
print("Verificação A*x:", verificacao)
# Saída esperada: Verificação A*x: [5. 4.]

# Calculando a inversa da matriz A
A_inversa = np.linalg.inv(A)

# Multiplicando a inversa pelo vetor B para encontrar a solução
x_inversa = A_inversa @ B # ou np.dot(A_inversa, B)

print("Solução usando a inversa:", x_inversa)
# Saída esperada: Solução usando a inversa: [2. 1.] 