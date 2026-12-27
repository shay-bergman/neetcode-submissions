/**
 * Definition of Interval:
 * class Interval {
 * public:
 *     int start, end;
 *     Interval(int start, int end) {
 *         this->start = start;
 *         this->end = end;
 *     }
 * }
 */

class Solution {
public:
    bool canAttendMeetings(vector<Interval>& intervals) {
        if (intervals.empty()) return true;
        sort(intervals.begin(), intervals.end(),
             [](const Interval& a, const Interval& b) {
             return a.start < b.start; });
        int prev = intervals.front().end;
        for (size_t j = 1; j < intervals.size(); j++) {
            Interval i = intervals[j];
            if (i.start < prev) return false;
            prev = i.end;
        }
        return true;
    }
};
