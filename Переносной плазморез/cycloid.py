import numpy as np
import matplotlib.pyplot as plt

# Параметры передачи
Zr = 30  # Число роликов внешнего кольца
Zd = 29  # Число зубьев циклоидального диска
delta_Z = Zr - Zd  # Разница зубьев
m = 2    # Модуль (мм)

# Расчёт геометрии
R = (m * Zr) / 2  # Радиус делительной окружности роликов
r = (delta_Z / Zr) * R  # Радиус катящейся окружности
e = R - r  # Эксцентриситет
print(R, r)
# Параметрическое уравнение гипоциклоиды
theta = np.linspace(0, 2*np.pi, 1000)
x = (R - r) * np.cos(theta) + r * np.cos((R - r)/r * theta)
y = (R - r) * np.sin(theta) - r * np.sin((R - r)/r * theta)

# Визуализация
plt.figure(figsize=(10, 10))
plt.plot(x, y, linewidth=2, color='b')
plt.scatter(0, 0, color='r', s=50, label='Центр редуктора')
plt.axis('equal')
plt.title(f'Профиль циклоидальной передачи (Zr={Zr}, Zd={Zd})')
plt.xlabel('X (мм)')
plt.ylabel('Y (мм)')
plt.grid(True)
plt.legend()
plt.show()