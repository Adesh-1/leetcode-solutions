# 3360. Stone Removal Game
# in python
class Solution:
    def canAliceWin(self, n: int) -> bool:
        take = 10
        alice_turn = True

        while take > 0 and n >= take:
            n -= take
            take -= 1
            alice_turn = not alice_turn

        return not alice_turn

# in java
class Solution {
    public boolean canAliceWin(int n) {
        int take = 10;
        boolean aliceTurn = true;

        while (take > 0 && n >= take) {
            n -= take;
            take--;
            aliceTurn = !aliceTurn;
        }

        return !aliceTurn;
    }
}
