from collections import Counter
def solution(X, Y):
    x = list(map(str,X))
    y = list(map(str,Y))
    x_c = Counter(x)
    y_c = Counter(y)
    ans = []
    for i in x_c:
        m = min(x_c[i],y_c[i])
        if m != 0:
            for _ in range(m):
                ans.append(i)
    
    ans.sort(reverse=True)
    
    if not ans:
        return "-1"
    if ans[0] == '0':
        return "0"
    
    return "".join(ans)