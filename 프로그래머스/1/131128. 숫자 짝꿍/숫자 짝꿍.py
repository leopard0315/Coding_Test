from collections import Counter # Counter함수 라이브러리

def solution(X, Y):
    x = list(map(str,X))
    y = list(map(str,Y))
    
    # Counter함수를 사용해서 해당 딕셔너리를 통해 각 원소의 개수를 미리 세어둔다 <- count함수와의 차이
    x_c = Counter(x)
    y_c = Counter(y)
    ans = []
    
    for i in x_c:
        m = min(x_c[i],y_c[i]) # 만약 공통원소가 있다면 최솟값이 1이상이고, 공통원소가 없다면 최솟값은 0이다.
        # 공통 원소가 있다면, 최솟값만큼 리스트 추가
        if m != 0: 
            for _ in range(m):
                ans.append(i)
    
    # 크기순서대로 내림차순 정렬
    ans.sort(reverse=True)
    
    # 해당 리스트가 비어있다면, 공통 원소가 없다 -> -1 반환
    if not ans:
        return "-1"
    # 0번째 원소가 "0"이라면, 해당 원소안에는 "0"밖에 없다는 뜻이다.
    if ans[0] == '0':
        return "0"
    
    # 위의 2가지 경우가 아니라면, X,Y의 짝꿍 문자열을 반환한다.
    return "".join(ans)