# 3545. Minimum Deletions for At Most K Distinct Characters
# in python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = sorted(Counter(s).values(), reverse=True)

        ans, n = 0, len(c)

        while n > k:
            ans += c.pop()
            n -= 1

        return ans

# in java
class Solution {
    public int minDeletion(String s, int k) {
        int[] freq = new int[26];

        for (char ch : s.toCharArray())
            freq[ch - 'a']++;

        Arrays.sort(freq);

        int ans = 0;
        int distinct = 0;

        for (int f : freq)
            if (f > 0)
                distinct++;

        for (int i = 0; i < 26 && distinct > k; i++)
            if (freq[i] > 0) {
                ans += freq[i];
                distinct--;
            }

        return ans;
    }
}
