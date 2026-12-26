# 3842. Toggle Light Bulbs
# in python
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = set()

        for bulb in bulbs:
            if bulb in ans:
                ans.remove(bulb)
            else:
                ans.add(bulb)

        return sorted(ans)

# in java
class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        Set<Integer> set = new HashSet<>();

        for (int bulb : bulbs)
            if (set.contains(bulb))
                set.remove(bulb);
            else
                set.add(bulb);

        List<Integer> ans = new ArrayList<>(set);
        Collections.sort(ans);

        return ans;
    }
}
