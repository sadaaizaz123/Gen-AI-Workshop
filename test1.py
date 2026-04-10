def sort_numbers_keeps_special(lst):
    nums = sorted([x for x in lst if isinstance(x, (int, float))])
    result = []
    num_index = 0
    for x in lst:
        if isinstance(x, (int, float)):
            result.append(nums[num_index])
            num_index += 1
        else:
            result.append(x)
    return result