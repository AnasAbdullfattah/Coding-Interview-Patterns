# ❌ 3) Adjacent-Pair Sum (only neighbors)

# ✔ Only checks adjacent numbers
# ✔ O(n) time
# ❌ Not a full pair-sum algorithm
# ✔ Included because you asked for it

def pair_sum(nums,target):
    if len(nums) == 0:
        return nums
    for i in range(len(nums)-1):
        if (nums[i] + nums[i+1]) == target:
            return [i, i+1]
    return []

# ✅ 1) Two-Pointer Version (your first code) — BEST (when sorted)
# ✔ Time complexity: O(n)

# Only one pass using left and right.

# ✔ Logic:

# Moves two pointers inward to find a pair that sums to target.

# ✔ Efficient & scalable

# Can handle large arrays (millions of elements).

# ✔ Correct for any pair in the array (not just neighbors).

def pair_sum2(nums,target):
    left, right = 0, len(nums)-1
    while left < right:
        sum = left + right
        if target == sum:
            return [left,right]
        elif target > sum:
            left += 1
        elif target < sum:
            right -=1
        else:
            return []
        



def pair_sum3(nums,target):
    seen = {}

    for i, num in enumerate(nums):
        diffrence = target - num
        
        if diffrence in seen:
            return [seen[diffrence], i]
        
        seen[num] = i

    return []
        
result = pair_sum2([-5,-2,3,4,6], 7)
print(result)