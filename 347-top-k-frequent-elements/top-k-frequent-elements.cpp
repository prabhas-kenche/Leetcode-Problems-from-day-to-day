class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {

        unordered_map<int, int> mp;

        for(auto i : nums){
            mp[i]++;
        }

        vector<pair<int, int>> freq;

        for(auto i : mp){
            freq.push_back({i.second, i.first});
        }

        sort(freq.rbegin(), freq.rend());

        vector<int> ans;

        for(int i = 0; i < k; i++){
            ans.push_back(freq[i].second);
        }

        return ans;
    }
};