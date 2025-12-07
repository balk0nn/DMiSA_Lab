"""
D-арная мин-куча с поддержкой decrease_key.
Используется в алгоритме Прима.
"""


class DHeap:
    """D-куча (с минимумом в корне) с быстрым decrease_key по value."""

    def __init__(self, d: int = 3):

        """
        :param d: d - число потомков узла
        """

        self.d = d
        self._data = []          # список пар (приоритет, элемент)
        self._pos = {}           # словарь value -> индекс в _data

    def __len__(self):
        return len(self._data)

    def _parent(self, i):
        return (i - 1) // self.d if i > 0 else None

    def _children(self, i):
        return range(self.d * i + 1, min(self.d * i + self.d + 1, len(self._data)))

    def push(self, key, value):

        """
        Добавляет в кучу пару ключ - значение
        :param key: приоритет элемента
        :param value: элемент
        """

        self._data.append((key, value))
        self._pos[value] = len(self._data) - 1
        self._emersion(len(self._data) - 1)

    def pop(self):

        """
        Удаляет и возвращает элемент с наивысшим(минимальным) приоритетом
        :return: Пара (приоритет, элемент)
        """

        if not self._data:
            raise IndexError("Пустая куча")
        self._swap(0, len(self._data) - 1)
        key, value = self._data.pop()
        del self._pos[value]
        if self._data:
            self._diving(0)
        return key, value

    def decrease_key(self, value, new_key):

        """
        Повышает приоритет заданного элемента
        :param value: элемент
        :param new_key: новое значение приоритета
        :return:
        """

        i = self._pos[value]
        old_key, _ = self._data[i]
        if new_key > old_key:
            raise ValueError("Новый ключ больше старого")
        self._data[i] = (new_key, value)
        self._emersion(i)

    def _swap(self, i, j):
        self._data[i], self._data[j] = self._data[j], self._data[i]
        self._pos[self._data[i][1]] = i
        self._pos[self._data[j][1]] = j

    def _emersion(self, i):
        while i > 0:
            parent = self._parent(i)
            if self._data[i][0] < self._data[parent][0]:
                self._swap(i, parent)
                i = parent
            else:
                break

    def _diving(self, i):
        while True:
            smallest = i
            for child in self._children(i):
                if self._data[child][0] < self._data[smallest][0]:
                    smallest = child
            if smallest != i:
                self._swap(i, smallest)
                i = smallest
            else:
                break