from DJS.djs import DJS


def kruskal_mst(graph):

    """
    Находит сумму весов ребер минимального остовного дерева алгоритмом Краскалла
    :param graph: Граф для поиска MST
    :return: сумма весов ребер в MST
    """

    uf = DJS(graph.n)
    total = 0
    for u, v, w in sorted(graph.edges, key=lambda e: e[2]):
        if uf.union(u, v):
            total += w
    return total