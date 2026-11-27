# def high_and_low(numbers):
#     nums = numbers.split()
    
#     highest = int(nums[0])
#     lowest = int(nums[0])
    
#     for num in nums:
#         num = int(num)
        
#         if num > highest:
#             highest = num
            
#             if num < lowest:
#                 lowest = num
                
#     return str(highest) + " " + str(lowest)

# print(high_and_low("-1 2 3 4 5"))

def reverse_words(s):
    words = s.split()
    result = ""
        
    for word in words:
        new_word = ""
        
        for i in range(len(word) -1, -1, -1):
            new_word = new_word + word[i]
            
        result = result + new_word + " "
        
    return result.strip()

print(reverse_words("Hello World"))