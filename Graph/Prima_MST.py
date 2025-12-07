from heap.d_heap import DHeap


def prim_mst(graph, d=3):

    """
    Возвращает сумму весов ребер минимального остовного алгоритмом Прима
    :param graph: Граф для поиска MST
    :param d: кратность узла кучи
    :return: Сумма весов ребер MST
    """

    n = graph.n
    in_mst = [False] * n
    heap = DHeap(d)
    total = 0

    heap.push(0, 0)
    for v in range(1, n):
        heap.push(float('inf'), v)

    while len(heap):
        key, u = heap.pop()
        if in_mst[u]:
            continue
        in_mst[u] = True
        total += key
        for v, w in graph.adj[u]:
            if not in_mst[v]:
                try:
                    heap.decrease_key(v, w)
                except KeyError:
                    pass
                except ValueError:
                    pass
    return total