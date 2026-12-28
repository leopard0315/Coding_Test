def solution(schedules, timelogs, startday):
    # 토요일이랑 일요일은 제외
    # 출근 희망시각 + 10분까지 가능
    # 모든 시각에는 시에 100을 곱한다.
    
    answer = 0
    for i in range(len(timelogs)):
        late = 0 # 0: 지각안함, 1: 지각함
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
                print(stand) # 출근 희망시간 + 10
                print(j) # 실제 출근시간
                print(answer)
                print(startday)
                print()
                
                startday += 1
                if stand < int(j): # 출근희망시간 + 10 < 실제 출근 희망 시간
                    late = 1
                    # break
        if late == 0:
            answer += 1
    return answer