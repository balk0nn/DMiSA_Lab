"""
Система разделенных множеств с объединением по рангу и сжатием путей.
Используется в алгоритме Краскалла.
"""


class DJS:

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):

        """
        :param x: элемент
        :return: Канонический элемент мно-ва, которому принадлежит x
        """

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):

        """
        Объединяет два множества в DJS
        :param a: Имя (канонический элемент) мн-ва U_1
        :param b: Имя (канонический элемент) мн-ва U_2
        """

        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1
        return True
