def solution(today, terms, privacies):
    result = []
    today = list(map(int,today.split('.'))) # 현재 날짜
    print(today)
    num = 1
    for i in privacies:
        collection_date, term_type = i.split()
        date = list(map(int,collection_date.split('.'))) # date = [yyyy,mm,dd]
        for j in terms:
            if term_type == j[0]:
                terms_type, month = j.split() # 여기서 month는 1~100 이하
                year = int(month) // 12
                m = int(month) % 12
                date[0] = date[0] + year
                date[1] = date[1] + m
                if date[1] > 12:
                    date[0] += 1
                    date[1] = date[1] % 12
                break
        
        print(date) # 유효기간 날짜 
        # 결국 현재날짜가 유효기간 날짜보다 크거나 같으면 파기해야함
        if today[0] > date[0]:
            result.append(num)
        elif today[0] == date[0]:
            if today [1] > date[1]:
                result.append(num)
            elif today[1] == date[1]:
                if today[2] >= date[2]:
                    result.append(num)
        num += 1       
    return result