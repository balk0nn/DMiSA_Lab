import pytest
import networkx as nx

from Graph.graph import Graph
from Graph.Prima_MST import prim_mst
from Graph.Kruskal_MST import kruskal_mst


# Небольшой граф для тестов
@pytest.fixture
def small_graph():
    """
    Создаём маленький граф для проверки MST.
    Вершины: 0,1,2,3
    Рёбра:
        0-1: 1
        0-2: 3
        0-3: 4
        1-2: 2
        2-3: 5
    """
    g = Graph(4)
    g.add_edge(0, 1, 1)
    g.add_edge(0, 2, 3)
    g.add_edge(0, 3, 4)
    g.add_edge(1, 2, 2)
    g.add_edge(2, 3, 5)
    return g


# Сравнение с NetworkX
def mst_weight_networkx(graph: Graph):
    """
    Используем NetworkX для вычисления MST веса.
    """
    G_nx = nx.Graph()
    for u, v, w in graph.edges:
        G_nx.add_edge(u, v, weight=w)
    mst = nx.minimum_spanning_tree(G_nx, weight='weight')
    total_weight = sum(d['weight'] for u, v, d in mst.edges(data=True))
    return total_weight


# Тесты
def test_prim_mst(small_graph):
    w_expected = mst_weight_networkx(small_graph)
    w_prim = prim_mst(small_graph, d=3)
    assert w_prim == w_expected, f"Prim MST вес {w_prim}, ожидаемый {w_expected}"


def test_kruskal_mst(small_graph):
    w_expected = mst_weight_networkx(small_graph)
    w_kruskal = kruskal_mst(small_graph)
    assert w_kruskal == w_expected, f"Kruskal MST вес {w_kruskal}, ожидаемый {w_expected}"


@pytest.mark.parametrize("n, m", [
    (5, 7),
    (6, 9),
    (7, 12),
])
def test_random_small_graph(n, m):
    from Graph.graph import random_connected_graph
    g = random_connected_graph(n, m, seed=42)
    w_expected = mst_weight_networkx(g)
    w_prim = prim_mst(g, d=3)
    w_kruskal = kruskal_mst(g)
    assert w_prim == w_expected, f"Prim MST вес {w_prim}, ожидаемый {w_expected}"
    assert w_kruskal == w_expected, f"Kruskal MST вес {w_kruskal}, ожидаемый {w_expected}"