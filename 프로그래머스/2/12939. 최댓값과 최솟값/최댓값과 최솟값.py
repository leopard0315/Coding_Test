def solution(s):
    list_s = list(map(int,s.split()))
    Max = max(list_s)
    Min = min(list_s)
    return str(Min) + ' ' + str(Max)