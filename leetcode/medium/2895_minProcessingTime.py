import heapq
import json
import math
from collections import defaultdict, deque
from functools import cache
from typing import List


class Solution:
    def minProcessingTime(self, processorTime: List[int], tasks: List[int]) -> int:
        processorTime.sort()
        tasks.sort(key=lambda x: -x)

        res = 0

        for i in range(len(processorTime)):
            pt = processorTime[i]
            batch = tasks[i*4: 4 + i*4]
            maxTask = max(batch)
            res = max(res, pt + maxTask)


        return res


def test():
    params = [
        {
            "input": [[8,10], [2,2,3,1,8,7,4,5]],
            "output": 16,
        },
        {
            "input": [[10,20], [2,3,1,2,5,8,4,3]],
            "output": 23,
        },
    ]
    solution = Solution()

    for param in params:
        processorTime, tasks = param["input"]
        result = solution.minProcessingTime(processorTime, tasks)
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
