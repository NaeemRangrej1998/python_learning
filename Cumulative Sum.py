def cumulative_sum(nums):
    previous_num = 0

    for i in range(nums):
        sum=previous_num+i
        print("current number is ",i , "previous number is ",previous_num,"sum is ",sum)
        previous_num=i

print(cumulative_sum(10))