import heapq
import json
from collections import defaultdict, deque
from functools import cache
from typing import List



class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        @cache
        def calculate(num):
            if num == 1:
                return 0

            if num % 2 == 0:
                return 1 + calculate(num // 2)

            return 1 + calculate(1 + num *  3)

        nums = [(calculate(i), i) for i in range(lo, hi+1)]
        nums.sort()

        # print(nums)

        return nums[k-1][1]


def test():
    params = [
        {
            "input": [12, 15, 2],
            "output": 13,
        },
        {
            "input": [7, 11, 4],
            "output": 7,
        },
    ]
    solution = Solution()

    for param in params:
        lo, hi, k = param["input"]
        result = solution.getKth(lo, hi, k)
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
