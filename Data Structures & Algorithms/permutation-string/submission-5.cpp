class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        if (s1.size() > s2.size()) return false;
        unordered_map<char, int> s1Count, s2Count;
        for (int i = 0; i < s1.size(); i++) {
            s1Count[s1[i]]++;
            s2Count[s2[i]]++;
        }
        if (s1Count == s2Count) return true;
        int L = 0;
        for (size_t R = s1.size(); R < s2.size(); R++){
            s2Count[s2[R]]++;
            s2Count[s2[L]]--;
            if (s2Count[s2[L]] == 0) s2Count.erase(s2[L]);
            if (s1Count == s2Count) return true; 
            L++;
        } 
        return false;
    }
};
