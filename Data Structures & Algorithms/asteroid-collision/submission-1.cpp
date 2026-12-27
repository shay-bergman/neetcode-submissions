class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        vector<int> stack;
        stack.reserve(asteroids.size());
        for (int ast : asteroids) {
            bool explode = false;
            while (stack.size() and stack.back() > 0 and ast < 0 and !explode) {
                if (stack.back() == -1 * ast) {
                    explode = true;
                    stack.pop_back();
                }
                else if (stack.back() > -1 * ast) {
                    explode = true;
                }
                else {
                    stack.pop_back();
                }
            }
            if (!explode) {
                stack.push_back(ast);
            }
        }
        return stack;
    }
};