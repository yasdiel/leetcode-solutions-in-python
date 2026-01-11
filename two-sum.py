def twoSum(nums:list[int], target:int):
    result = []
    for i in range(0, len(nums)):
        if ((target - nums[i]) in nums and i != nums.index(target - nums[i])):
            result.append(i)
            result.append(nums.index(target - nums[i]))
            return result
    return []
        
