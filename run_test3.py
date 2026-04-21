class DummyLoader:
    def __iter__(self):
        yield 1
        yield 2

class TqdmDummy:
    def __init__(self, iterable):
        self.iterable = iterable
    def __iter__(self):
        for obj in self.iterable:
            yield obj

pbar = TqdmDummy(DummyLoader())
for i in pbar:
    print("first", i)
for i in pbar:
    print("second", i)
