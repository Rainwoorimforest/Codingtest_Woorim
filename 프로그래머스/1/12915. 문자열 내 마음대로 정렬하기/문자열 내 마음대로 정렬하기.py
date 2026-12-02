def solution(strings, n):
    answer = []
    temp_dict = {}
    
    for idx, s in enumerate(strings):
        temp_dict[idx] = s
    
    sorted_tuple_items = sorted(temp_dict.items(), key=lambda x:(x[1][n], x[1])) # items가 튜플, sorted 이후에도 튜플
    answer = [v for _,v in sorted_tuple_items]  
    # answer = list(temp_dict.sort(lambda x:(x[idx][n], x[idx])))
    # AttributeError: 'dict' object has no attribute 'sort'
    
    return answer