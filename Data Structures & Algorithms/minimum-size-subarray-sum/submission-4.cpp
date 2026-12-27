class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        size_t minLen = -1, curr = 0, L = 0;
        for (size_t R = 0; R < nums.size(); R++) {
            curr += nums[R];
            while (curr >= target) {
                minLen = min(minLen, R - L + 1);
                curr -= nums[L++];
            }
        }
        return minLen != (size_t)-1 ? minLen : 0;
    }
};