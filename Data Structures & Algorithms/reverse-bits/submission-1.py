class Solution:
    def reverseBits(self, n: int) -> int:
        reversed_n = 0
        print("Use https://www.youtube.com/watch?v=PywybHkTtPo")
        for i in range(32):
            reversed_n = reversed_n << 1
            bit = n & 1
            reversed_n = reversed_n | bit
            n= n >> 1
        return reversed_n

        