class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        set<vector<int>> out;
        sort(nums.begin(), nums.end());

        for (int i = 0; i < n - 2; i++) {
            if (nums[i] > 0) break;
            else if (i > 0 && nums[i] == nums[i-1]) continue;
            else {
                int L = i + 1, R = n - 1, target = -nums[i];
                while (L < R) {
                    int sum = nums[L] + nums[R];
                    if (sum > target) R--;
                    else if (sum < target) L++;
                    else {
                        out.insert({nums[L++], nums[R--], -target});
                    }
                }
            }
        }
        return vector<vector<int>>(out.begin(), out.end());
    }
};
