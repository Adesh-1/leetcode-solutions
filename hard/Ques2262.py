# 2262. Total Appeal of A String
# in python
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26

        ans = 0

        for i in range(n):
            idx = ord(s[i]) - ord("a")

            ans += (i - last[idx]) * (n - i)

            last[idx] = i

        return ans

# in java
class Solution {
    public long appealSum(String s) {
        int n = s.length();
        int[] last = new int[26];

        Arrays.fill(last, -1);

        long ans = 0;

        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';

            ans += (long) (i - last[idx]) * (n - i);

            last[idx] = i;
        }

        return ans;
    }
}
