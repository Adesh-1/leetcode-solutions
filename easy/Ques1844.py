# 1844. Replace All Digits with Characters
# in python
class Solution:
    def replaceDigits(self, s: str) -> str:
        ns = []

        for ch in s:
            if ch.isalpha():
                ns.append(ch)
            else:
                ns.append(chr(ord(ns[-1]) + int(ch)))

        return "".join(ns)

# in java
class Solution {
    public String replaceDigits(String s) {
        StringBuilder sb = new StringBuilder();

        for (char ch : s.toCharArray()) {
            if (Character.isLetter(ch))
                sb.append(ch);
            else
                sb.append((char) (sb.charAt(sb.length() - 1) + (ch - '0')));
        }

        return sb.toString();
    }
}
