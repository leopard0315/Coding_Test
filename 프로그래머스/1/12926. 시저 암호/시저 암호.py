def solution(s, n):
    s_list = list(s)
    for i in range(len(s_list)):
        # 대문자 or 소문자인 경우
        if s_list[i].isalpha():
            # 소문자인 경우
            if ord(s_list[i]) >= 97:
                num = ord(s_list[i]) + n # 아스키코드로 변환
                if num > 122:
                    num = num % 122 + 96
            # 대문자인 경우
            elif ord(s_list[i]) >= 65:
                num = ord(s_list[i]) + n
                if num > 90:
                    num = num % 90 + 64
                    
            s_list[i] = chr(num) # 아스키코드 -> 문자로 변환
        # 공백인 경우
        else:
            continue
        
    return (''.join(s_list))