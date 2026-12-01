def remove_duplicates(lst):
    unique=[]
    for i in lst:
        if i not in unique:
            unique.append(i)
            
    return unique

print(remove_duplicates([1,1,2,2,3,4,5]))