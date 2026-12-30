# 452. Minimum Number of Arrows to Burst Balloons
# in python
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x: x[1])
        arrow, last = 0, float("-inf")

        for bottom, top in points:
            if bottom > last:
                arrow += 1
                last = top

        return arrow

# in java
class Solution {
    public int findMinArrowShots(int[][] points) {
        Arrays.sort(points, (a, b) -> Integer.compare(a[1], b[1]));

        int arrow = 0;
        long last = Long.MIN_VALUE;

        for (int[] p : points) {
            int bottom = p[0];
            int top = p[1];

            if (bottom > last) {
                arrow ++;
                last = top;
            }
        }
        return arrow;
    }
}
