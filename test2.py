import numpy as np
a = np.array([10, 20, 30, 40])
b = np.arange(4)

c = a + b
print(c)

d = 10 * np.sin(a)
print(d)

print(b)
print(b < 3)

a1 = np.array([[1, 1],
               [0, 1]])
b1 = np.arange(4).reshape((2, 2))
print(a1)
print(b1)
f = np.dot(a1, b1)
print(f)

g = np.random.random((2, 4))
print(g)

print(np.sum(g, axis = 1))
print(np.min(g, axis = 0))
print(np.max(g, axis = 1))