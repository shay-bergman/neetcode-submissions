class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int> curr;
        curr.reserve(nums.size());
        vector<vector<int>> out;
        out.reserve(size_t{1} << nums.size());
        helper(0, curr, out, nums);
        return out;
    }
private:
    void helper(int i, vector<int>& curr, vector<vector<int>>& out, const vector<int>& nums){
        if (i >= (int)nums.size()){
            out.push_back(curr);
            return;
        }
        curr.push_back(nums[i]);
        helper(i+1, curr, out, nums);
        curr.pop_back();
        helper(i+1, curr, out, nums);
    }
};
