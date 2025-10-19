# Contagem Regressiva para Inicialização do Sistema
# Use for para exibir uma contagem regressiva de 10 até 0 e, ao final, mostre “Sistema inicializado com sucesso!” 
import time
tempo = 0
for tempo in reversed(range(0,11,1)):
    print(tempo)
    tempo -= 1
    time.sleep(1)
print("Sistema inicializado com sucesso!")
