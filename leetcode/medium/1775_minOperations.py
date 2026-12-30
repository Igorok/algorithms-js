import heapq
import json
import math
from collections import defaultdict, deque
from functools import cache
from typing import List


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        memo1 = [0]*7
        memo2 = [0]*7
        sum1 = 0
        sum2 = 0

        for n in nums1:
            memo1[n] += 1
            sum1 += n

        for n in nums2:
            memo2[n] += 1
            sum2 += n

        if sum1 == sum2:
            return 0

        if sum1 > sum2:
            sum1, sum2 = sum2, sum1
            memo1, memo2 = memo2, memo1

        res = 0

        left = 1
        right = 6

        def processLeft(left):
            nonlocal memo1, memo2, sum1, sum2

            n = 0
            diff = 6 - left

            while memo1[left] > 0:
                d = sum2 - sum1

                if d == 0:
                    return n

                if diff >= d:
                    sum1 += d
                    n += 1
                    memo1[d] += 1
                    memo1[left] -= 1
                    return n
                else:
                    sum1 += diff
                    n += 1
                    memo1[6] += 1
                    memo1[left] -= 1

            return n


        def processRight(right):
            nonlocal memo1, memo2, sum1, sum2

            n = 0
            diff = right - 1

            while memo2[right] > 0:
                d = sum2 - sum1
                if d == 0:
                    return n

                if diff >= d:
                    memo2[d] += 1
                    memo2[right] -= 1
                    sum2 -= d
                    n += 1
                    return n
                else:
                    memo2[right] -= 1
                    memo2[1] += 1
                    sum2 -= diff
                    n += 1

            return n


        while left < 6 or right > 1:
            if right > 1 and memo2[right] == 0:
                right -= 1
                continue

            if left < 6 and memo1[left] == 0:
                left += 1
                continue

            if 6 - left >= right - 1:
                if left < 6:
                    res += processLeft(left)
                if right > 1:
                    res += processRight(right)
            else:
                if right > 1:
                    res += processRight(right)
                if left < 6:
                    res += processLeft(left)


            if sum1 == sum2:
                return res

        if sum1 == sum2:
            return res

        return -1

'''
1 1 1 - 3
1 5 5 6 - 17

1 1 6 - 8
1 5 5 1 - 12

1 5 6 - 12
1 5 5 1 - 12


'''


def test():
    params = [
        {
            "input": [[1,2,3,4,5,6], [1,1,2,2,2,2]],
            "output": 3,
        },
        {
            "input": [[1,1,1,1,1,1,1], [6]],
            "output": -1,
        },
        {
            "input": [[6,6], [1]],
            "output": 3,
        },
    ]
    solution = Solution()

    for param in params:
        nums1, nums2 = param["input"]
        result = solution.minOperations(nums1, nums2)
        correct = json.dumps(result) == json.dumps(param["output"])

        msg = "SUCCESS" if correct else "ERROR"
        msg += "\n"
        if not correct:
            msg += "input " + json.dumps(param["input"]) + "\n"
            msg += "output " + json.dumps(param["output"]) + "\n"
            msg += "result " + json.dumps(result) + "\n"

        print(msg)


if __name__ == "__main__":
    test()
