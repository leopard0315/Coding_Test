def solution(strings, n):
    answer = []
    order = {}
    for i in strings:
        order[i] = i[n]
    return sorted(order.keys(),key=lambda x:(order[x],x))
    