import types

class FlatIterator:
    def __init__(self, list_of_lists):
        self.list_of_lists = list_of_lists
        self.outer_idx = 0
        self.inner_idx = 0

    def __iter__(self):
        self.outer_idx = 0
        self.inner_idx = 0
        return self

    def __next__(self):
        while self.outer_idx < len(self.list_of_lists):
            current_list = self.list_of_lists[self.outer_idx]

            if self.inner_idx < len(current_list):
                item = current_list[self.inner_idx]
                self.inner_idx += 1
                return item

            self.outer_idx += 1
            self.inner_idx = 0

        raise StopIteration

def flat_generator(list_of_lists):
    for inner in list_of_lists:
        for item in inner:
            yield item

def test_1():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
        FlatIterator(list_of_lists_1),
        ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
        flat_generator(list_of_lists_1),
        ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)

if __name__ == '__main__':
    test_1()
    test_2()
    print(0)