def solution(phone_book):
    answer = False
    phone_book.sort()
    for i in range(len(phone_book)-1):
        answer = phone_book[i+1].startswith(phone_book[i]) 
        if answer == True:
            return False
        else :
            continue
    return True