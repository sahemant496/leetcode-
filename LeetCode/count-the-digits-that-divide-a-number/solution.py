class Solution:
    def countDigits(self, num: int) -> int:
        temp=num
        count=0
        while(temp>0):
            val=temp%10
            if(num%val==0):
                count+=1
            temp//=10
            
        return count

           