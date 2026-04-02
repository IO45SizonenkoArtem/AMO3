import math


def func_test(x):
    return math.sin(x)


def func_variant(x):
    if x == 0: return 0  # Математичний захист
    return math.exp(-(x + 1 / x))


def generate_nodes(func, a, b, steps):
    h = (b - a) / steps
    x_nodes = [a + i * h for i in range(steps + 1)]
    y_nodes = [func(x) for x in x_nodes]
    return x_nodes, y_nodes



def divided_differences(x, y):
    n = len(y)
    coef = [0.0] * n
    F = [[0.0] * n for _ in range(n)]

    for i in range(n):
        F[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            F[i][j] = (F[i + 1][j - 1] - F[i][j - 1]) / (x[i + j] - x[i])

    for i in range(n):
        coef[i] = F[0][i]

    return coef


def newton_poly(x_val, x_nodes, coef, n):
    result = coef[0]
    product = 1.0
    for i in range(1, n + 1):
        product *= (x_val - x_nodes[i - 1])
        result += coef[i] * product
    return result



def analyze_errors_at_point(func, a, b, x_val, steps=12):
    x_nodes, y_nodes = generate_nodes(func, a, b, steps)
    coef = divided_differences(x_nodes, y_nodes)

    exact_val = func(x_val)
    results = []

    for n in range(1, 11):
        P_n = newton_poly(x_val, x_nodes, coef, n)
        P_n_plus_1 = newton_poly(x_val, x_nodes, coef, n + 1)
        P_n_plus_2 = newton_poly(x_val, x_nodes, coef, n + 2)

        D_n = P_n - P_n_plus_1
        D_Dn = P_n_plus_1 - P_n_plus_2

        k_D = abs(D_Dn / D_n) if D_n != 0 else 0.0

        exact_error = P_n - exact_val

        results.append({
            'n': n,
            'P_n': P_n,
            'D_n': D_n,
            'k_D': k_D,
            'exact_error': exact_error
        })

    return results


def generate_plot_data(func, a, b, n_list, steps=12, plot_points=100):
    x_nodes, y_nodes = generate_nodes(func, a, b, steps)
    coef = divided_differences(x_nodes, y_nodes)

    h_plot = (b - a) / plot_points
    x_vals = [a + i * h_plot for i in range(plot_points + 1)]

    plot_data = {n: [] for n in n_list}

    for x_val in x_vals:
        for n in n_list:
            P_n = newton_poly(x_val, x_nodes, coef, n)
            P_n_plus_1 = newton_poly(x_val, x_nodes, coef, n + 1)
            D_n = abs(P_n - P_n_plus_1)

            if D_n > 1e-16:
                log_err = -math.log10(D_n)
            else:
                log_err = 16

            plot_data[n].append(log_err)

    return x_vals, plot_data