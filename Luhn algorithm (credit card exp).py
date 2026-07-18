def verify_card_number(card_num):
    cleared_one = card_num.replace("-","")
    cleared = cleared_one.replace(" ", "")
    card_nums = []
    for num in cleared:
        card_nums.append(int(num))
    length = len(card_nums) - 1

    for i in range(length - 1,-1,-2):
        doubled = card_nums[i] * 2 
        if doubled > 9:
            card_nums[i] = doubled - 9
        else:
            card_nums[i] = doubled
    total = 0
    for num in card_nums:
        total += num
    if total%10 == 0:
        return("VALID!")
    else:
        return("INVALID!")
    
print(verify_card_number('1234 5678 9012 3456'))
print(verify_card_number('4111-1111-1111-1111'))
print(verify_card_number)
    # %10 = 0 valid
