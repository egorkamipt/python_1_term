import sys
class ExtendedList(list):
    @property
    def reversed(get):
        return get[::-1]
    R = reversed
    @property
    def first(get):
        return get[0]
    @first.setter
    def first(get, x):
        get[0] = x
    F = first
    @property
    def last(get):
        return get[len(get) - 1]

    @last.setter
    def last(get, x):
        get[len(get) - 1] = x
    L = last
    @property
    def size(get):
        return len(get)
    @size.setter
    def size(get, x):
        size = len(get)
        if x < size:
            for i in range(size - 1, x - 1, -1):
                del get[i]
        else:
            get += [None] * (x - len(get))
    S = size
exec(sys.stdin.read())