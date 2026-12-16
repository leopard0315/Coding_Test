# 2번째 방법

# deque
from collections import deque
import sys
input = sys.stdin.readline

# 입력
N = int(input())
A = list(map(int,input().split()))
B = list(map(int,input().split()))
M = int(input())
C = list(map(int,input().split()))
result = []
answer = []

for i in range(len(A)):
    if A[i] == 0:
        result.append(B[i])

q = deque(result)
def queuestack(num):
    q.appendleft(num)
    return str(q.pop())

for j in range(len(C)):
    answer.append(queuestack(C[j]))

# 출력
print(' '.join(answer))