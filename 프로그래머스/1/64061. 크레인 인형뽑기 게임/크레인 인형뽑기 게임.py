def solution(board, moves):
    bucket = [] # 바구니
    miss_doll = 0 # 사라진 인형의 개수
    
    for n in moves:
        doll = 0 # 기계가 집은 인형
        
        # 1. 기계가 doll을 잡도록 하는 코드
        for i in range(len(board)):
            
            # 1) 기계가 doll을 잡은 경우
            if board[i][int(n)-1] != 0:
                doll = board[i][int(n)-1]
                board[i][int(n)-1] = 0                
                break
                
            # # 2) 기계가 doll을 잡지 못한 경우
            # else:
            #     pass
        
        # 2. 기계가 bucket에 추가하는 코드
        if not bucket: # bucket 안에 원소가 없다면
            if doll != 0:
                bucket.append(doll)
        else: # bucket안에 원소가 있다면
            # bucket 마지막 원소와 doll이 일치하는지 확인
            if bucket[-1] == doll:
                bucket.pop()
                miss_doll += 2
            else:
                # 일치하지않는다면, 원소 추가
                bucket.append(doll)
    
    return miss_doll