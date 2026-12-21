# 39. Combination Sum
# in python
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []

        def backtrack(start, path, total):
            if total == target:
                ans.append(path[:])
                return

            if total > target:
                return

            for i in range(start, len(candidates)):
                path.append(candidates[i])
                backtrack(i, path, total + candidates[i])
                path.pop()

        backtrack(0, [], 0)

# in java
class Solution {

    List<List<Integer>> ans = new ArrayList<>();

    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        backtrack(candidates, target, 0, new ArrayList<>(), 0);
        return ans;
    }

    private void backtrack(int[] candidates, int target, int start, List<Integer> path, int total) {
        if (total == target) {
            ans.add(new ArrayList<>(path));
            return;
        }

        if (total > target)
            return;

        for (int i = start; i < candidates.length; i++) {
            path.add(candidates[i]);
            backtrack(candidates, target, i, path, total + candidates[i]);
            path.remove(path.size() - 1);
        }
    }
}
