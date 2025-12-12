x1 = [1, 2]
y1 = x1
x1.append(3)
assert type(y1) is list
assert y1 == [1, 2, 3]

x2 = {3, 4}
y2 = x2
assert type(y2) is set
assert y2 == {3, 4}

x3 = {"a": 1}
y3 = x3["a"] + 2
assert type(y3) is int
assert y3 == 3
