# 2295. Replace Elements in an Array
# in python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = {}

        for i, num in enumerate(nums):
            mp[num] = i

        for old, new in operations:
            ind = mp[old]

            nums[ind] = new

            mp.pop(old)
            mp[new] = ind

        return nums

# in java
class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        HashMap<Integer, Integer> map = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            map.put(nums[i], i);
        }

        for (int[] op : operations) {
            int old = op[0];
            int newVal = op[1];

            int ind = map.get(old);

            nums[ind] = newVal;

            map.remove(old);
            map.put(newVal, ind);
        }

        return nums;
    }
}
