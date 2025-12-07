import csv
import math
import time
from tqdm import tqdm

from Graph.graph import random_connected_graph
from Graph.Prima_MST import prim_mst
from Graph.Kruskal_MST import kruskal_mst


def benchmark(
    outfile="results.csv",
    ns=range(500, 10001, 500),
    edges_per_vertex=15,
    d_values=(2, 3, 6)
):
    """
    Замеряет время работы Прима (для разных d) и Краскалла.
    Сохраняет результаты в CSV.

    CSV format:
        n, m, prim_d3, prim_d6, prim_d10, kruskal
    """

    with open(outfile, "w", newline="") as f:
        writer = csv.writer(f)
        header = ["n", "m"] + [f"prim_d{d}" for d in d_values] + ["kruskal"]
        writer.writerow(header)

        for n in tqdm(ns, desc="Total progress"):
            m = edges_per_vertex * n

            # генерируем граф
            g = random_connected_graph(n, m)

            # замеры Прима
            prim_times = []
            for d in d_values:
                start = time.time()
                prim_mst(g, d=d)
                prim_times.append(time.time() - start)

            # замер Краскалла
            start = time.time()
            kruskal_mst(g)
            kruskal_time = time.time() - start

            # запись строки
            writer.writerow([n, m] + prim_times + [kruskal_time])

    print(f"\nSaved results to {outfile}")


if __name__ == "__main__":
    benchmark()