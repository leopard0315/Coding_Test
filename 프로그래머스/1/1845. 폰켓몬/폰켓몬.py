def solution(nums):
    answer = 0
    standard= len(nums) // 2
    set_nums = set(nums)
    
    if len(set_nums) < standard:
        return len(set_nums)
    else:
        return standard