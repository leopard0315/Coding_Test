def solution(strings, n):
    order = {}
    for i in strings:
        order[i] = i[n]
        
    return sorted(order.keys(),key=lambda x:(order[x],x)) # 글자가 동일한 경우, 문자열의 사전순대로 먼저 오도록 정렬하기
    