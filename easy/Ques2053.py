# 2053. Kth Distinct String in an Array
# in python
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c = Counter(arr)

        for num in arr:
            if c[num] == 1:
                k -= 1
                if k == 0:
                    return num

        return ""

# in java
class Solution {
    public String kthDistinct(String[] arr, int k) {
        Map<String, Integer> map = new HashMap<>();

        for (String num : arr)
            map.put(num, map.getOrDefault(num, 0) + 1);

        for (String num : arr) {
            if (map.get(num) == 1) {
                k -= 1;
                if (k == 0)
                    return num;
            }
        }

        return "";
    }
}
