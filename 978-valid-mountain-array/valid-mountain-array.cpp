class Solution {
public:
    bool validMountainArray(vector<int>& arr) {
        int n = arr.size();

        if(n < 3) return false;

        if(arr[0] > arr[1]) return false;

        int i = 0;
        int top = 0;

        while(i < n - 1){
            if(arr[i] < arr[i + 1]){
                i++;
            } else {
                top=1;
                break;
            }
        }

        while(i < n - 1){
            if(arr[i] > arr[i + 1]){
                i++;
            } else {
                top=2;
                break;
            }
        }

        if(top == 1) return true;
        else return false;
    }
};