class Solution {
public:
    bool checkPerfectNumber(int num) {
        long long sumofd=0;
        for(int i=1;i<num;i++)
        {
            if(num%i==0)
            {
                sumofd+=i;
            }
        }
        if(sumofd==num)
        {
            return true;
        }
        else
        {
            return false;
        }
    }
};