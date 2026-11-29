# Baekjoon 1978번
# 소수 찾기
# N개중에서 소수가 몇개인지 찾는 프로그램 작성하기 -> 에라토스테네스의 체

# 입력
N = int(input())
array = list(map(int,input().split()))

# 에라토스테네스의 체
prime = [True for i in range(1001)]
prime[0], prime[1] = False, False

for i in range(2,1001):
    if prime[i]:
        j = 2
        while i * j <= 1000:
            prime[i*j] = False
            j += 1

# 주어진 원소 배열이 소수인지 확인하기
count = 0
for i in array:
    if prime[i]:
        count += 1

# 출력
print(count)