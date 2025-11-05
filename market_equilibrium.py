import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
from scipy.stats import linregress

# Дані спостережень
prices = np.array([1.1, 1.4, 1.75, 2.2, 2.8, 3.25, 4.05, 5.25])
demand = np.array([120, 95, 73, 55, 42, 36, 28, 20])
supply = np.array([20, 33, 50, 62, 75, 84, 98, 125])

subsidy = 0.6

print("=" * 70)
print("АНАЛІЗ РИНКОВОЇ РІВНОВАГИ")
print("=" * 70)

slope_d, intercept_d, r_value_d, p_value_d, std_err_d = linregress(demand, prices)
print("\n1. ФУНКЦІЯ ПОПИТУ:")
print(f"   P_d = {intercept_d:.4f} + {slope_d:.4f} * Q_d")
print(f"   Коефіцієнт кореляції R² = {r_value_d**2:.4f}")

slope_s, intercept_s, r_value_s, p_value_s, std_err_s = linregress(supply, prices)
print("\n2. ФУНКЦІЯ ПРОПОЗИЦІЇ:")
print(f"   P_s = {intercept_s:.4f} + {slope_s:.4f} * Q_s")
print(f"   Коефіцієнт кореляції R² = {r_value_s**2:.4f}")


a_d = -intercept_d / slope_d
b_d = 1 / slope_d
a_s = -intercept_s / slope_s
b_s = 1 / slope_s

print("\n   Пряма форма функцій:")
print(f"   Q_d = {a_d:.4f} + {b_d:.4f} * P")
print(f"   Q_s = {a_s:.4f} + {b_s:.4f} * P")

# 2. Знаходження точки ринкової рівноваги


P_eq = (a_s - a_d) / (b_d - b_s)
Q_eq = a_d + b_d * P_eq

print("\n3. ТОЧКА РИНКОВОЇ РІВНОВАГИ (без субсидії):")
print(f"   P* = {P_eq:.4f}")
print(f"   Q* = {Q_eq:.4f}")

# 3. Дослідження стабільності рівноваги

print("\n4. АНАЛІЗ СТАБІЛЬНОСТІ РІВНОВАГИ:")
print(f"   Нахил функції попиту (зворотна форма): {slope_d:.4f}")
print(f"   Нахил функції пропозиції (зворотна форма): {slope_s:.4f}")

if slope_d < slope_s:
    stability = "СТАБІЛЬНА"
    print(f"   Висновок: Рівновага {stability}")
    print("   Пояснення: При відхиленні від рівноваги ринкові сили повертають систему")
    print("              до рівноважного стану (нахил попиту < нахилу пропозиції).")
else:
    stability = "НЕСТАБІЛЬНА"
    print(f"   Висновок: Рівновага {stability}")
    print("   Пояснення: При відхиленні від рівноваги система віддаляється від")
    print("              рівноважного стану.")

epsilon_d = b_d * P_eq / Q_eq  
epsilon_s = b_s * P_eq / Q_eq 

print(f"\n   Еластичність попиту в точці рівноваги: {epsilon_d:.4f}")
print(f"   Еластичність пропозиції в точці рівноваги: {epsilon_s:.4f}")

# 4. Вплив субсидії на ринкову рівновагу


intercept_s_new = intercept_s - subsidy
a_s_new = -intercept_s_new / slope_s
b_s_new = b_s  

print("\n5. НОВА ФУНКЦІЯ ПРОПОЗИЦІЇ (з субсидією):")
print(f"   P_s_new = {intercept_s_new:.4f} + {slope_s:.4f} * Q_s")
print(f"   Q_s_new = {a_s_new:.4f} + {b_s_new:.4f} * P")

P_eq_new = (a_s_new - a_d) / (b_d - b_s_new)
Q_eq_new = a_d + b_d * P_eq_new

print("\n6. НОВА ТОЧКА РИНКОВОЇ РІВНОВАГИ (з субсидією):")
print(f"   P*_new = {P_eq_new:.4f}")
print(f"   Q*_new = {Q_eq_new:.4f}")

print("\n7. ЗМІНА ПАРАМЕТРІВ РІВНОВАГИ:")
print(f"   ΔP = {P_eq_new - P_eq:.4f} (зміна ціни)")
print(f"   ΔQ = {Q_eq_new - Q_eq:.4f} (зміна кількості)")
print(f"   Відносна зміна ціни: {(P_eq_new - P_eq) / P_eq * 100:.2f}%")
print(f"   Відносна зміна кількості: {(Q_eq_new - Q_eq) / Q_eq * 100:.2f}%")

# 5. Побудова графіків
fig, ax = plt.subplots(figsize=(12, 8))

Q_range = np.linspace(0, 150, 300)
P_demand = intercept_d + slope_d * Q_range
P_supply = intercept_s + slope_s * Q_range
P_supply_new = intercept_s_new + slope_s * Q_range

ax.plot(Q_range, P_demand, 'b-', linewidth=2, label='Попит (D)')
ax.plot(Q_range, P_supply, 'r-', linewidth=2, label='Пропозиція (S)')
ax.plot(Q_range, P_supply_new, 'g--', linewidth=2, label='Пропозиція з субсидією (S\')')

ax.scatter(demand, prices, color='blue', s=80, alpha=0.6, marker='o', 
           edgecolors='darkblue', linewidth=1.5, label='Дані попиту')
ax.scatter(supply, prices, color='red', s=80, alpha=0.6, marker='s', 
           edgecolors='darkred', linewidth=1.5, label='Дані пропозиції')

ax.plot(Q_eq, P_eq, 'ko', markersize=12, label=f'Рівновага: E({Q_eq:.2f}, {P_eq:.2f})')
ax.axhline(y=P_eq, color='gray', linestyle=':', alpha=0.5)
ax.axvline(x=Q_eq, color='gray', linestyle=':', alpha=0.5)

ax.plot(Q_eq_new, P_eq_new, 'mo', markersize=12, 
        label=f'Рівновага з субсидією: E\'({Q_eq_new:.2f}, {P_eq_new:.2f})')
ax.axhline(y=P_eq_new, color='magenta', linestyle=':', alpha=0.5)
ax.axvline(x=Q_eq_new, color='magenta', linestyle=':', alpha=0.5)

ax.annotate('', xy=(Q_eq_new, P_eq_new), xytext=(Q_eq, P_eq),
            arrowprops=dict(arrowstyle='->', color='purple', lw=2))

Q_subsidy_point = 60
P_supply_original = intercept_s + slope_s * Q_subsidy_point
P_supply_subsidized = intercept_s_new + slope_s * Q_subsidy_point
ax.annotate('', xy=(Q_subsidy_point, P_supply_subsidized), 
            xytext=(Q_subsidy_point, P_supply_original),
            arrowprops=dict(arrowstyle='<->', color='green', lw=2))
ax.text(Q_subsidy_point + 5, (P_supply_original + P_supply_subsidized) / 2, 
        f'Субсидія\n{subsidy}', fontsize=10, color='green', weight='bold')

ax.set_xlabel('Кількість (Q)', fontsize=12, weight='bold')
ax.set_ylabel('Ціна (P)', fontsize=12, weight='bold')
ax.set_title('Аналіз ринкової рівноваги з урахуванням субсидії для виробника', 
             fontsize=14, weight='bold', pad=20)
ax.legend(loc='upper right', fontsize=10, framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--')
ax.set_xlim(0, 140)
ax.set_ylim(0, 6)

textstr = f'Стабільність: {stability}\n'
textstr += f'Субсидія: {subsidy}\n'
textstr += f'ΔP = {P_eq_new - P_eq:.2f}\n'
textstr += f'ΔQ = {Q_eq_new - Q_eq:.2f}'
props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
ax.text(0.02, 0.98, textstr, transform=ax.transAxes, fontsize=10,
        verticalalignment='top', bbox=props)

plt.tight_layout()
plt.savefig('/Users/jabka/Soft/Uni/eco+eco/lab3/market_equilibrium.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 70)
print("Графік збережено у файл: market_equilibrium.png")
print("=" * 70)
plt.show()

print("\nАНАЛІЗ ЗАВЕРШЕНО!")

