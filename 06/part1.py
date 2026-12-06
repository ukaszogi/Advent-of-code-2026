lines = [
"7-8",
"6-9,8",
"1-4,6",
"5-7,6,2",
"9-2,4",
"3-1",
"8-3",
]

with open("06/input.txt", "r") as file:
    lines = [line.strip() for line in file]

graph_dict :dict[int, list[int]] = {}


# HACK: This assumes no connection was described twice. Not robust enought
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
        
while len(graph_dict) > 4:
    deleted = []
    for (k, v) in graph_dict.items():
        if len(v) <= 2:
            deleted.append(k)
    for k in deleted:
        also = graph_dict.pop(k)
        for ck in also:
            graph_dict[ck].remove(k)
print(graph_dict)
