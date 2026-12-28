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
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        int minV = min(p->val, q->val), maxV = max(p->val, q->val);
        while (root) {
            int val = root->val;
            if (val == minV or val == maxV or (minV < val && val < maxV)) return root;
            else if (val > maxV) root = root->left;
            else root = root->right;
        }
        return 0;
    }
};
