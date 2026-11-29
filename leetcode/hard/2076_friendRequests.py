import heapq
import json
from collections import Counter, defaultdict, deque
from functools import lru_cache
from typing import List

class DSU:
    def __init__(self, n):
        self.__parents = [i for i in range(n)]
        self.__cnt = [1]*n

    def getParent(self, node):
        if self.__parents[node] == node:
            return node

        parent = self.getParent(self.__parents[node])
        self.__parents[node] = parent
        return parent

    def setParent(self, node1, node2):
        parent1 = self.getParent(node1)
        parent2 = self.getParent(node2)

        if parent1 == parent2:
            return

        cnt1 = self.__cnt[parent1]
        cnt2 = self.__cnt[parent2]

        if cnt1 >= cnt2:
            self.__parents[parent2] = parent1
            self.__cnt[parent1] += cnt2
        else:
            self.__parents[parent1] = parent2
            self.__cnt[parent2] += cnt1


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        M = len(requests)
        res = [False] * M

        friends = DSU(n+2)

        for i in range(M):
            n1, n2 = requests[i]

            p1 = friends.getParent(n1)
            p2 = friends.getParent(n2)

            if p1 == p2:
                res[i] = True
                continue

            isOk = True
            for restr1, restr2 in restrictions:
                pr1 = friends.getParent(restr1)
                pr2 = friends.getParent(restr2)

                if (pr1 == p1 and pr2 == p2) or (pr1 == p2 and pr2 == p1):
                    isOk = False
                    break

            if isOk:
                friends.setParent(p1, p2)

            res[i] = isOk


        return res

'''

n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]
Output: [true,false,true,false]


0, 4
3, 1



'''


def test():
    params = [
        {
            "input": [3, [[0,1]], [[0,2],[2,1]]],
            "output": [True,False],
        },
        {
            "input": [3, [[0,1]], [[1,2],[0,2]]],
            "output": [True,False],
        },
        {
            "input": [5, [[0,1],[1,2],[2,3]], [[0,4],[1,2],[3,1],[3,4]]],
            "output": [True,False,True,False],
        },
    ]
    solution = Solution()

    for param in params:
        n, restrictions, requests = param["input"]
        result = solution.friendRequests(n, restrictions, requests)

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
