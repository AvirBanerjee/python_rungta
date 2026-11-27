def sort(nums):
    n=len(nums)
    for i in range(0,n-1):
        for j in range(i+1,n):
            if nums[i] > nums [j]:
                temp=nums[i]
                nums[i]=nums[j]
                nums[j]=temp

arr=[14,7,13,23,20]
sort(arr)
print(arr)

