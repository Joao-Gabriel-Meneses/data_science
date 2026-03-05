# automatic tests and AssertionError:

def smallest_item(xs):
    return min(xs)

assert smallest_item([10, 5, 1, 40, 1000]) == 1
assert smallest_item([10, 100, 4000, 30, -590]) == -590

#can use in the entry/input of the function

def max_item(xg):
    assert xg, "empty list no max item"
    assert xg is None, "None value received"
    return max(xg)
max_item([])