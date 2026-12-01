"""

1201. Ugly Number III

An ugly number is a positive integer that is divisible by a, b, or c.

Given four integers n, a, b, and c, return the nth ugly number.

Example 1:

Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.
Example 2:

Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.
Example 3:

Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
 

Constraints:

1 <= n, a, b, c <= 109
1 <= a * b * c <= 1018
It is guaranteed that the result will be in range [1, 2 * 10**9].

"""
import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a,b)
        ac = math.lcm(a,c)
        bc = math.lcm(b,c)
        abc = math.lcm(a,b,c)

        def count_ugly_numbers(k: int) -> int:
            return (
                (k//a) + (k//b) + (k//c)
                - (k//ab) - (k//ac) - (k//bc)
                + (k//abc)
            )
        # lower bound binary
        lo = 1
        hi = 2 * (10**9)
        while lo < hi:
            mid = (lo + hi) // 2
            if count_ugly_numbers(mid) < n:
                lo = mid + 1
            else:
                hi = mid
        return lo


"""

This one involved a lot more math than I expected after trying to brute force count the ugly numbers. I had to read other solutions and ask AI to understand.

Least Common Multiple (LCM) used as math.lcm(x,y) finds the smallest common multiple between the numbers, which here are used between each given value, and all of them together.

The math: given k, find the ugly numbers (divisible by a b and c) individually, subtract the numbers that get counted twice (the ab, ac, bc counts), then add back in the numbers that were divisible by all three because they get un-counted in the subtraction 

Example: if number X is divisible by A B and C, it gets counted thrice in the first addition, then subtracted thrice. It gets added back in as a single value in the last step.

The complexity in brute force is O(N*M) where N is the target n and M is the smallest divisor. Lower bound binary search cuts it down to O(log(N*M)). With constraints (2*10**9==2billion), binary will take at most 31 steps to find the answer. Brute force can take 2billion steps.

"""