# 1992. Find All Groups of Farmland
# in python
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for r in range(m):
            for c in range(n):
                if (
                    land[r][c] == 1
                    and (r == 0 or land[r - 1][c] == 0)
                    and (c == 0 or land[r][c - 1] == 0)
                ):
                    r1, c1 = r, c

                    while r1 + 1 < m and land[r1 + 1][c]:
                        r1 += 1

                    while c1 + 1 < n and land[r][c1 + 1]:
                        c1 += 1

                    ans.append([r, c, r1, c1])

        return ans

# in java
class Solution {
    public int[][] findFarmland(int[][] land) {
        int m = land.length;
        int n = land[0].length;

        List<int[]> ans = new ArrayList<>();

        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (land[r][c] == 1 &&
                        (r == 0 || land[r - 1][c] == 0) &&
                        (c == 0 || land[r][c - 1] == 0)) {

                    int r1 = r;
                    int c1 = c;

                    while (r1 + 1 < m && land[r1 + 1][c] == 1) {
                        r1++;
                    }

                    while (c1 + 1 < n && land[r][c1 + 1] == 1) {
                        c1++;
                    }

                    ans.add(new int[] { r, c, r1, c1 });
                }
            }
        }

        return ans.toArray(new int[ans.size()][]);
    }
}
