def solution(schedules, timelogs, startday):
    # 토요일이랑 일요일은 제외
    # 출근 희망시각 + 10분까지 가능
    # 모든 시각에는 시에 100을 곱한다.
    
    answer = 0
    for i in range(len(timelogs)):
        late = False # 0: 지각안함, 1: 지각함
        stand = schedules[i] + 10
        if (stand % 100) >= 60:
            stand = (stand // 100 + 1) * 100 + (stand % 100) % 60

        for j in timelogs[i]:
            # 토요일인 경우
            if startday == 6:
                startday += 1
                continue
            # 일요일인 경우
            elif startday == 7:
                startday = startday % 7 + 1
                continue
            # 평일인 경우
            else:                
                if stand < int(j): # 출근희망시간 + 10 < 실제 직원 출근 시간
                    late = True
                    # break
                startday += 1
                
        # 만약 지각이 한번도 없다면 추가한다.
        # 지각이 한번이라도 있다면 late변수가 1로 바뀌어있을것
        if late == False:
            answer += 1
    return answer