import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
np.random.seed(42)
X = np.random.rand(50, 1) * 100  
Y = 3.5 * X + np.random.randn(50, 1) * 20
model = LinearRegression()
model.fit(X, Y)
Y_pred = model.predict(X)
print(f"y = {model.coef_[0][0]:.4f} * x + {model.intercept_[0]:.4f}")
x_inp = float(input(" nhập giá trị đầu vào: "))
Y_result= model.predict([[x_inp]]) 
print("Giá trị đầu ra= ",Y_result)
plt.figure(figsize=(6,4)) 
plt.scatter(X, Y, color='blue', label='Data Points') 
plt.plot(X, Y_pred, color='red', linewidth=2, label='Regression Line') 
plt.title('Linear Regression on Random Dataset')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True)
plt.show()
