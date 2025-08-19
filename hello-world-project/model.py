# model.py

import joblib
from sklearn.linear_model import LinearRegression
import numpy as np

# 1. Crie os dados de treino
X_train = np.array([1, 2, 3, 4, 5, 6]).reshape(-1, 1) # Entrada
y_train = np.array([2, 4, 6, 8, 10, 12]) # Saída (o dobro)

# 2. Treine o modelo
model = LinearRegression()
model.fit(X_train, y_train)

# 3. Salve o modelo treinado em um arquivo
# Ele será usado mais tarde para fazer a previsão
joblib.dump(model, 'model.joblib')

print("Modelo treinado e salvo como model.joblib")
print(f"Coeficiente: {model.coef_[0]:.2f}")