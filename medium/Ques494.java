// 494. Target Sum
// in java
class Solution {
    public int findTargetSumWays(int[] nums, int target) {
        int sum = 0;

        for (int num : nums) {
            sum += num;
        }

        if (Math.abs(target) > sum || (sum + target) % 2 != 0)
            return 0;

        int newTarget = (sum + target) / 2;
        int n = nums.length;

        int[][] dp = new int[n + 1][newTarget + 1];

        dp[0][0] = 1;

        for (int i = 1; i <= n; i++) {
            for (int j = 0; j <= newTarget; j++) {

                int v = nums[i - 1];

                dp[i][j] = dp[i - 1][j];       // case of not taken 

                if (v <= j) {                 
                    // if condition found true then add to taken bcz not taken already initialize to dp[i][j]
                    dp[i][j] += dp[i - 1][j - v];   
                }
            }
        }

        return dp[n][newTarget];
    }
}

// in python
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)

        if abs(target) > total or (total + target) % 2 != 0:
            return 0

        n = len(nums)
        m = (total + target) // 2

        dp = [[0] * (m + 1) for _ in range(n + 1)]

        dp[0][0] = 1

        for i in range(1, n + 1):
            for j in range(m + 1):
                v = nums[i - 1]

                dp[i][j] = dp[i - 1][j]

                if v <= j:
                    dp[i][j] += dp[i - 1][j - v]

        return dp[n][m]
