# 2.1
def pair(h, t):
    return lambda f: f(h, t)

def head(p):
    return p(lambda h, t: h)

def tail(p):
    return p(lambda h, t: t)

# 2.2
def make_list(*args):
    def build(iterator):
        try:
            val = next(iterator)
            return pair(val, build(iterator))
        except StopIteration:
            return None
    return build(iter(args))

# 2.3
def list_to_string(lst):
    if lst is None:
        return "[]"

    def build_str(l):
        if l is None:
            return ""
        if tail(l) is None:
            return str(head(l))
        return str(head(l)) + ", " + build_str(tail(l))

    return "[" + build_str(lst) + "]"

# 2.4
def list_range(low, high):
    if low > high:
        return None
    return pair(low, list_range(low + 1, high))

# 2.5
def foldl(func, lst, acc):
    if lst is None:
        return acc
    return foldl(func, tail(lst), func(acc, head(lst)))

# 2.6
def list_sum(lst):
    return foldl(lambda acc, x: acc + x, lst, 0)

# 2.7
def fact(n):
    return foldl(lambda acc, x: acc * x, list_range(1, n), 1)

# 2.8
def list_to_py(lst):
    return foldl(lambda acc, x: acc + [x], lst, [])

# 2.9
def list_reverse(lst):
    return foldl(lambda acc, x: pair(x, acc), lst, None)

# 2.10
def foldr(func, lst, acc):
    if lst is None:
        return acc
    return func(head(lst), foldr(func, tail(lst), acc))

# 2.11
def list_map(func, lst):
    return foldr(lambda x, acc: pair(func(x), acc), lst, None)

# 2.12
def list_filter(pred, lst):
    return foldr(lambda x, acc: pair(x, acc) if pred(x) else acc, lst, None)

# 2.13
def sum_odd_squares(lst):
    odds = list_filter(lambda x: x % 2 != 0, lst)
    squares = list_map(lambda x: x * x, odds)
    return list_sum(squares)

# 2.14
def list_concat(lst1, lst2):
    return foldr(lambda x, acc: pair(x, acc), lst1, lst2)

# 2.15
def list_replace(lst, index, value):
    if index == 0:
        return pair(value, tail(lst))
    return pair(head(lst), list_replace(tail(lst), index - 1, value))


# Тесты
if __name__ == "__main__":
    lst = make_list(1, 2, 3, 4, 5)

    print(f"2.2: {list_to_string(lst)}")
    print(f"2.1 head: {head(lst)}, tail: {list_to_string(tail(lst))}")
    print(f"2.4: {list_to_string(list_range(3, 7))}")
    print(f"2.6: {list_sum(lst)}")
    print(f"2.7: {fact(5)}")
    print(f"2.8: {list_to_py(lst)}")
    print(f"2.9: {list_to_string(list_reverse(lst))}")
    print(f"2.11: {list_to_string(list_map(lambda x: x * 10, lst))}")
    print(f"2.12: {list_to_string(list_filter(lambda x: x % 2 == 0, lst))}")
    print(f"2.13: {sum_odd_squares(lst)}")
    print(f"2.14: {list_to_string(list_concat(make_list(1, 2), make_list(3, 4, 5)))}")
    print(f"2.15: {list_to_string(list_replace(lst, 2, 99))}")
