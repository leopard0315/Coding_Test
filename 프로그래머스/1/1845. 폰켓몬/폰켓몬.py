def solution(nums):
# 풀이1
#     standard= len(nums) // 2
#     set_nums = set(nums)
    
#     if len(set_nums) < standard:
#         return len(set_nums)
#     else:
#         return standard

# 풀이2
    return min(len(nums)//2, len(set(nums)))