import heapq
import json
from collections import defaultdict, deque
from functools import cache
from typing import List


class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        adj = [[] for i in range(n+1)]
        for s, e in dislikes:
            adj[s].append(e)
            adj[e].append(s)

        groups = [-1]*(n+1)
        def dfs(node):
            for nei in adj[node]:
                if groups[node] == groups[nei]:
                    return False
                if groups[nei] != -1:
                    continue

                groups[nei] = (groups[node] + 1) % 2
                r = dfs(nei)
                if not r:
                    return False

            return True

        for i in range(1, n+1):
            if groups[i] != -1:
                continue

            groups[i] = 0
            r = dfs(i)
            if not r:
                return False


        return True

def test():
    params = [
        {
            "input": [4, [[1,2],[1,3],[2,4]]],
            "output": True,
        },
        {
            "input": [3, [[1,2],[1,3],[2,3]]],
            "output": False,
        },
    ]
    solution = Solution()

    for param in params:
        n, dislikes = param["input"]
        result = solution.possibleBipartition(n, dislikes)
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
