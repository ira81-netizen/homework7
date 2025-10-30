
def raise_to_degrees(num, max_degree):
    i = 0
    for _ in range(max_degree):
        yield num**i
        i += 1
res = raise_to_degrees(3,10)
print(res)
for _ in res:
    print(_)