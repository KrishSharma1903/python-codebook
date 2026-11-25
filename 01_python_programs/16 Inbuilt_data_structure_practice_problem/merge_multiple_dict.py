def merge_3_dict(dict1,dict2,dict3):
    merge_dict = dict1.copy()

    for key , value in dict2.items():
        merge_dict[key] = value

    for key , value in dict3.items():
            merge_dict[key] = value
    return merge_dict


print(merge_3_dict({'a': 1, 'b': 2}, {'c': 3, 'd': 4}, {'e': 5, 'f': 6}))