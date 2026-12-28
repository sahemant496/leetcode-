class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        add=[]
        for i in range(1,n+1):
            if(i%3==0 and i%5==0):
                add.append("FizzBuzz")
            elif(i%3==0):
                add.append("Fizz")
            elif(i%5==0):
                add.append("Buzz")
            else:
                add.append(str(i))
        return add