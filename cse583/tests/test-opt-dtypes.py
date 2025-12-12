x1 = 1
y1 = x1 + 2
assert type(y1) is int
assert y1 == 3

x2 = "str"
y2 = x2 + "ing"
assert type(y2) is str
assert y2 == "string"

x3 = 3.0
y3 = x3 * 2
assert type(y3) is float
assert y3 == 6.0

x4 = None
y4 = x4 is None
assert type(y4) is bool
assert y4 is True

x5 = ...
y5 = x5
assert type(y5) is type(Ellipsis)
assert y5 is Ellipsis

x6 = (1, "test")
y6 = x6[1]
assert type(y6) is str
assert y6 == "test"
