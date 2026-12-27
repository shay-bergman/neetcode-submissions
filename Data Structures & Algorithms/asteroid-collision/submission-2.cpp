class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        vector<int> survivors;
        survivors.reserve(asteroids.size());

        for (int ast : asteroids) {
            bool alive = true;
            while (alive && ast < 0 && !survivors.empty() && survivors.back() > 0) {
                const int top = survivors.back();
                if (top <= -ast) survivors.pop_back();  // top is smaller or equal: it explodes
                alive = top < -ast;                     // ast survives only if it is bigger
            }
            if (alive) survivors.push_back(ast);
        }
        return survivors;
    }
};