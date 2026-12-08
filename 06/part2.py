with open("06/input.txt", "r") as file:
    lines = [line.strip() for line in file]

graph_dict :dict[int, list[int]] = {}

for line in lines:
    node = int(line.split("-")[0])
    conn = [int(num) for num in line.split("-")[1].split(",")]

    if node in graph_dict:
        graph_dict[node].extend(conn)
    else:
        graph_dict[node] = conn

    for c_node in conn:
        if c_node in graph_dict:
            graph_dict[c_node].append(node)
        else:
            graph_dict[c_node] = [node]
        
corners = []
for node, conns in graph_dict.items():
    if len(conns) == 2:
        corners.append(node)

def bfs(starting_node):
    q, p, next = {starting_node}, set(), set()
    dist = 0
    dist_dict = {}
    while len(q):
        for node in q:
            dist_dict[node] = dist
            for conn in graph_dict[node]:
                if conn in q or conn in p:
                    continue
                next.add(conn)
        dist += 1
        p.update(q)
        q = next
        next = set()
    return dist_dict

nw = bfs(corners[0])
if nw[corners[1]] < max(nw[corners[2]], nw[corners[3]]):
    ne = bfs(corners[1])
else:
    ne = bfs(corners[2])

class V(tuple):
    """
    A friendly tuple wrapper so that i have mul, add and divisions
    """
    def __new__(cls, *args):
        return super().__new__(cls, args)
    def __mul__(self, scalar):
        return V(*(x * scalar for x in self))
    __rmul__ = __mul__
    def __add__(self, other):
        return V(*(a + b for a,b in zip(self, other)))
    def __sub__(self, other):
        return self.__add__(other * -1)
    def __truediv__(self, denominator):
        return self * (1 / denominator)
    def __floordiv__(self, denominator):
        return V(*(x // denominator for x in self))

# INFO: Naive explanation:
# nw 0 1 2 3 4 5 6 ne
# 0 [\       /    ]
# 1 [  \   /      ]
# 2 [    X        ]
# 3 [  /   \      ]
# 4 [/       \    ]
# 5 [          \  ]
# 6 [            \]
#    6 5 4 3 2 1 0
# -----------------
# X at 2,2 => nw = 2+2 = 4  =>  x+y   = 4  => 2x-6 = -2 => x = 2
# X at 4,2 => ne = 4+2 = 6  => -x+y+6 = 6  => 2y+6 = 10 => y = 2
# (nw, ne) -> ((nw + ne - 6) / 2, (nw - ne + 6) / 2)
# 6 is here the size - 1, or mid * 2
        
# HACK: I KNOW the node of the id 499 IS the middle, but this comes from my input,
# which is personal, and therefore is not robust enought.
def coords(id, nw=nw, ne=ne, x=0, y=0):
    n = nw[499]  
    w = nw[id]
    e = ne[id]
    return V(x + (w + e - n) // 2, y + (w - e + n) // 2)

# INFO: Barycentric coords:
# Barycentric coordinates are like a weighted average of three known points.
# The weights are the signed areas (cross products) of the triangles.

# HACK: Since it's for a weighted average, we don't care about area scaling and the right hand rule.
def area(k1, k2, k3):
    a = coords(k1)
    b = coords(k2)
    c = coords(k3)
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

def locate(key):
    b_cords = (area(key, 2, 3), area(1, key, 3), area(1, 2, key))
    known = (V(47, 30), V(29, 59), V(56, 35))
    return sum([known[i] * b_cords[i] for i in range(3)], V(0,0)) // sum(b_cords)

print(locate(2026))

