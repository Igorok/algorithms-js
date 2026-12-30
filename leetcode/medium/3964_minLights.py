import heapq
import json
from collections import defaultdict, deque
from functools import cache
from typing import List

'''
Can you explain me the leetcode issue - 3964. Minimum Lights to Illuminate a Road?
i don't understand description

it looks, i just should iterate, check left and right border and inset lamp with radius 1. It looks easy, which traps can it have?

'''

class Solution:
    def minLights(self, lights: list[int]) -> int:
        N = len(lights)
        lamps = [(-1, 0)]
        for i in range(N):
            if lights[i] != 0:
                while lamps and lamps[-1][0]-lamps[-1][1] > i - lights[i]:
                    lamps.pop()
                lamps.append((i, lights[i]))

        M = len(lamps)

        res = 0
        rightId = 0
        leftLamp = lamps[0]

        for i in range(N):
            while rightId < M and lamps[rightId][0] < i:
                if rightId <= i and lamps[rightId][0]+lamps[rightId][1] > leftLamp[0] + leftLamp[1]:
                    leftLamp = lamps[rightId]

                rightId += 1

            rightCovered = N if rightId >= M else lamps[rightId][0] - lamps[rightId][1]
            leftCovered = leftLamp[0] + leftLamp[1]

            if i <= leftCovered or i >= rightCovered:
                continue

            res += 1
            leftLamp = (i+1, 1)


        return res

def test():
    params = [
        {
            "input": [0,0,0,0],
            "output": 2,
        },
        {
            "input": [0,0,0,2,0],
            "output": 1,
        },
        {
            "input": [0,0,1,1,4],
            "output": 0,
        },
    ]
    solution = Solution()

    for param in params:
        lights = param["input"]
        result = solution.minLights(lights)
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
