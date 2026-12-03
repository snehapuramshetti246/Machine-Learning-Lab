from scipy.optimize import minimize

def f(x):
    return (x[0]-3)**2

result = minimize(f, [0])

print("Minimum value:", round(result.fun, 4))
print("At x =", round(result.x[0], 4))