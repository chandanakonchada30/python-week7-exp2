#24331A05E2
#to pass a list as an argument to a function
def process_list(numbers):
    return [x * 2 for x in numbers]
nums = [1, 2, 3, 4]
result = process_list(nums)
print("Doubled list:",result)