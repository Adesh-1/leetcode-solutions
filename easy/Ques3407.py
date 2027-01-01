# 3407. Substring Matching Pattern
# in python
class Solution:
    def hasMatch(self, s: str, p: str) -> bool:
        a, b = p.split("*")

        i = s.find(a)
        if i == -1:
            return False

        j = s.find(b, i + len(a))

        return j != -1

# in java
class Solution {
    public boolean hasMatch(String s, String p) {
        String[] arr = p.split("\\*", -1);

        int i = s.indexOf(arr[0]);
        if (i == -1)
            return false;

        int j = s.indexOf(arr[1], i + arr[0].length());

        return j != -1;
    }
}
