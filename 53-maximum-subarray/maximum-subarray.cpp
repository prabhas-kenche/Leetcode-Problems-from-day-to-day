class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int pmax = 0;
        int subMax = nums[0];

        for(auto i : nums){
            pmax = max(pmax + i, i);
            subMax = max(pmax, subMax);
        }

        return subMax;
    }
};