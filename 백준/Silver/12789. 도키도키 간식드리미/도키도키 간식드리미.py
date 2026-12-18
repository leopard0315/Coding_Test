# 12789번 도키도키 간식드리미

# 입력
N = int(input())
line = list(map(int,input().split()))
distance = []
snack = [] # 실제 줄

for i in line:
    if len(distance) >= 1:
        if distance[-1] > i:
            distance.append(i)
        else:
            while(distance and distance[-1] < i):
                snack.append(distance.pop())
            distance.append(i)
    else:
        distance.append(i) 

while(len(distance) != 0):
    snack.append(distance.pop())

line_sort = sorted(line)

# 출력
if line_sort == snack:
    print("Nice")
else:
    print("Sad")