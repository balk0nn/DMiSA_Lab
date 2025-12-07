import csv
import math
import matplotlib.pyplot as plt


def plot(infile="results.csv"):
    ns = []
    ms = []
    prim_data = {}
    kruskal_times = []

    # читаем заголовок, чтобы узнать какие d есть
    with open(infile, "r") as f:
        reader = csv.reader(f)
        header = next(reader)

        prim_keys = [h for h in header if h.startswith("prim_d")]
        d_values = [int(h.split("d")[1]) for h in prim_keys]
        for d in d_values:
            prim_data[d] = []

        # читаем строки
        for row in reader:
            row = [float(x) for x in row]
            n, m = int(row[0]), int(row[1])
            ns.append(n)
            ms.append(m)

            # Prim(d)
            idx = 2
            for d in d_values:
                prim_data[d].append(row[idx])
                idx += 1

            # Kruskal
            kruskal_times.append(row[idx])

    plt.figure(figsize=(12, 7))

    # Prim
    for d in d_values:
        plt.plot(
            ns,
            prim_data[d],
            marker="o",
            markersize=4,
            label=f"Prim d={d}"
        )

    # Kruskal
    plt.plot(
        ns,
        kruskal_times,
        marker="o",
        markersize=4,
        linewidth=2,
        label="Kruskal"
    )

    # m log m
    kr_theory = [m * math.log(m) for m in ms]  # m log m

    # нормируем, чтобы быть выше всех реальных данных
    all_real_max = max(
        max(kruskal_times),
        *(max(prim_data[d]) for d in d_values)
    )
    scale = (all_real_max * 1.5) / max(kr_theory)
    kr_theory = [x * scale for x in kr_theory]

    plt.plot(ns, kr_theory, "--", color="gray", linewidth=2, label="m log m (theory)")

    plt.xlabel("n (число вершин)")
    plt.ylabel("Время (сек.)")
    plt.title("MST: сравнение алгоритмов и теоретической кривой")
    plt.grid()
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    plot()