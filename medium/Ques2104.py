# 2104. Sum of Subarray Ranges
# in python
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0

        for i in range(len(nums)):
            mini = maxi = nums[i]

            for j in range(i, len(nums)):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])

                ans += maxi - mini

        return ans

# in java
class Solution {
    public long subArrayRanges(int[] nums) {
        long ans = 0;

        for (int i = 0; i < nums.length; i++) {
            int max = nums[i];
            int min = nums[i];

            for (int j = i; j < nums.length; j++) {
                max = Math.max(max, nums[j]);
                min = Math.min(min, nums[j]);

                ans += max - min;
            }
        }
        return ans;
    }
}
