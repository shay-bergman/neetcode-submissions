class Solution {
public:
    int search(vector<int>& nums, int target) {
        int L = 0, R = nums.size() - 1;
        while (L <= R) {
            int mid = (L + R) / 2;
            for (int i : {mid, R}) {
                if (target == nums[i]) return i;
            }
            if (nums[mid] < target) {
                if (nums[mid] < nums[R] && nums[R] < target) R = mid - 1;
                else L = mid + 1;
            }
            else {
                if (target < nums[R] && nums[R] < nums[mid]) L = mid + 1;
                else R = mid - 1;
            }
        }
        return -1;
    }
};
