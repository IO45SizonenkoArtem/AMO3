import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import math
import logic


class InterpolationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Лабораторна робота №3")
        self.root.geometry("750x600")

        tk.Label(root, text="Інтерполяція функцій. Многочлен Ньютона", font=("Arial", 14, "bold"), fg="darkblue").pack(
            pady=10)

        tk.Label(root, text="Сизоненко Артем Олександрович", font=("Arial", 11, "bold")).pack()
        tk.Label(root, text="Група: ІО-45", font=("Arial", 11)).pack()
        tk.Label(root, text="Варіант: 15", font=("Arial", 11)).pack(pady=(0, 10))

        tk.Label(root, text="f(x) = e^{-(x + 1/x)} на відрізку [1, 3]", font=("Arial", 12, "italic")).pack(pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Аналіз тестової f(x) = sin(x)", width=30, command=self.run_test).pack(side="left",
                                                                                                         padx=10)
        tk.Button(btn_frame, text="Аналіз функції варіанту", width=30, command=self.run_variant).pack(side="left",
                                                                                                      padx=10)

        tk.Label(root, text="Таблиця оцінки похибок у середній точці відрізка:", font=("Arial", 10, "bold")).pack(
            pady=5)

        columns = ("n", "Pn", "Dn", "kD", "Exact")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
        self.tree.heading("n", text="Степінь (n)")
        self.tree.heading("Pn", text="Значення Pn(x)")
        self.tree.heading("Dn", text="Оцінка похибки (Dn)")
        self.tree.heading("kD", text="Розмитість (kD)")
        self.tree.heading("Exact", text="Точна похибка")

        self.tree.column("n", width=80, anchor="center")
        self.tree.column("Pn", width=150, anchor="center")
        self.tree.column("Dn", width=150, anchor="center")
        self.tree.column("kD", width=100, anchor="center")
        self.tree.column("Exact", width=150, anchor="center")

        self.tree.pack(pady=10)

        tk.Button(root, text="Побудувати графіки логарифмічної похибки", width=40, bg="lightblue",
                  font=("Arial", 10, "bold"), command=self.plot_graphs).pack(pady=15)

        self.current_func = None
        self.current_a = 0
        self.current_b = 0

    def run_test(self):
        self.current_func = logic.func_test
        self.current_a = 0
        self.current_b = math.pi / 2
        self.update_table(self.current_func, self.current_a, self.current_b, x_val=0.75)

    def run_variant(self):
        self.current_func = logic.func_variant
        self.current_a = 1
        self.current_b = 3
        self.update_table(self.current_func, self.current_a, self.current_b, x_val=2.0)

    def update_table(self, func, a, b, x_val):
        for row in self.tree.get_children():
            self.tree.delete(row)

        try:
            results = logic.analyze_errors_at_point(func, a, b, x_val, steps=15)
            for res in results:
                self.tree.insert("", "end", values=(
                    res['n'],
                    f"{res['P_n']:.8f}",
                    f"{res['D_n']:.2e}",
                    f"{res['k_D']:.2f}",
                    f"{res['exact_error']:.2e}"
                ))
        except Exception as e:
            messagebox.showerror("Помилка", f"Сталася помилка при обчисленнях: {e}")

    def plot_graphs(self):
        if not self.current_func:
            messagebox.showwarning("Увага", "Спочатку виберіть функцію (Тестову або Варіант)!")
            return

        try:
            n_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
            x_vals, plot_data = logic.generate_plot_data(self.current_func, self.current_a, self.current_b, n_list,
                                                         steps=15)

            plt.figure(figsize=(10, 6))
            plt.title("Оцінка похибки інтерполяції (-lg|Dn| від x)")

            for n in n_list:
                plt.plot(x_vals, plot_data[n], label=f"n={n}")

            plt.xlabel("x")
            plt.ylabel("-lg|Dn|")
            plt.grid(True)
            plt.legend(loc="upper right", bbox_to_anchor=(1.15, 1.0))
            plt.tight_layout()
            plt.show()
        except Exception as e:
            messagebox.showerror("Помилка", f"Не вдалося побудувати графіки: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = InterpolationApp(root)
    root.mainloop()