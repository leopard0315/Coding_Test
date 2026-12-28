# 답은 맞는데 시간초과가 남 -> 알고리즘 효율성 문제
# 딕셔너리를 통해서 해결하자 -> 시간복잡도 O(1)

def solution(players, callings):
    races = {}
    num = 0
    for j in players:
        races[j] = num
        num += 1
    
    for i in callings:
        second = races[i]
        first = second - 1
        loser = players[first]
        
        # 배열 내 변경
        players[second], players[first] = players[first], players[second]
        
        # 딕셔너리 값 변경
        races[loser] += 1
        races[i] -= 1
        
    return players
        