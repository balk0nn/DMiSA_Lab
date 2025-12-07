"""
Класс Граф с генератором случайных связных графов.
"""

import random


class Graph:

    def __init__(self, n):

        """
        :param n: Число вершин графа
        """

        self.n = n
        self.edges = []
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v, w):

        """
        Добавляет ребро в граф
        :param u: Первая вершина
        :param v: Вторая вершина
        :param w: Вес ребра
        """

        self.edges.append((u, v, w))
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))


def random_connected_graph(n: int, m: int, seed: int | None = None) -> Graph:

    """
    Генерирует случайный связный граф заданного размера
    :param n: Число вершин
    :param m: Число ребер
    :param seed: seed для воспроизводимости
    :return: Граф (класс Graph)
    """

    if seed is not None:
        random.seed(seed)

    g = Graph(n)
    used: set[tuple[int, int]] = set()

    # Ensure connectivity with a random spanning tree
    vertices = list(range(n))
    random.shuffle(vertices)
    for i in range(1, n):
        u = vertices[i]
        v = vertices[random.randint(0, i - 1)]
        w = random.randint(-20, 20)
        g.add_edge(u, v, w)
        used.add((min(u, v), max(u, v)))

    # Add remaining random edges
    while len(g.edges) < m:
        u, v = random.sample(range(n), 2)
        e = (min(u, v), max(u, v))
        if e in used:
            continue
        used.add(e)
        g.add_edge(u, v, random.randint(-20, 20))

    return g