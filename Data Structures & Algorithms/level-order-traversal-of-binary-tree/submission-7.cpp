/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    vector<vector<int>> levelOrder(TreeNode* root) {
        if (!root) return {};
        vector<vector<int>> out;
        deque<TreeNode*> q = {root};
        while (!q.empty()) {
            int n = q.size();
            vector<int> lvl;
            lvl.reserve(n);
            for (int i = 0; i < n; i++) {
                TreeNode* curr = q.front();
                q.pop_front();
                lvl.push_back(curr->val);
                if (curr->left) q.push_back(curr->left);
                if (curr->right) q.push_back(curr->right);
            }
            out.push_back(move(lvl));
        } 
        return out;
    }
};
