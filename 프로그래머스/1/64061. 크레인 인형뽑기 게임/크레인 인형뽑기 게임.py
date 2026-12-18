def solution(board, moves):
    bucket = [] # 바구니
    ans = 0 # 사라진 인형의 개수
    
    for n in moves:
        for i in range(len(board)):
            
            if board[i][int(n)-1] != 0:
                bucket.append(board[i][int(n)-1])
                board[i][int(n)-1] = 0           
                
                
                if len(bucket) > 1:
                    if bucket[-2] == bucket[-1]:
                        bucket.pop(-1)
                        bucket.pop(-1)
                        ans += 2
                    
                break
                
    return ans