# 3894. Traffic Signal Color
# in python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return 'Green'
        elif timer == 30:
            return 'Orange'
        elif 30 < timer <= 90:
            return 'Red'
        return 'Invalid'

# in java
class Solution {
    public String trafficSignal(int timer) {
        if (timer == 0)
            return "Green";
        else if (timer == 30)
            return "Orange";
        else if (timer > 30 && timer <= 90)
            return "Red";
        return "Invalid";
    }
}
