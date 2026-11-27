# 3411. Maximum Subarray With Equal Products
# in python
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            prod, g, l = 1, 0, 1

            for j in range(i, n):
                x = nums[j]

                prod *= x
                g = gcd(g, x)
                l = l * x // gcd(l, x)

                if prod == g * l:
                    length = j - i + 1
                    ans = max(ans, length)

        return ans

# in java
class Solution {
    private int gcd(int a, int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }

    public int maxLength(int[] nums) {
        int n = nums.length;
        int ans = 0;

        for (int i = 0; i < n; i++) {
            int prod = 1;
            int g = 0;
            int l = 1;

            for (int j = i; j < n; j++) {
                int x = nums[j];

                prod *= x;
                g = gcd(g, x);
                l = l * x / gcd(l, x);

                if (prod == g * l) {
                    int len = j - i + 1;
                    ans = Math.max(ans, len);
                }
            }
        }
        return ans;
    }
}
