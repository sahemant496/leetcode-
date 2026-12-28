class Solution:
    def isPalindrome(self, x: int) -> bool:
        temp=x
        rev=0
        while(temp>0):
            num=temp%10
            temp//=10
            rev=(rev*10)+num
        return rev==x


