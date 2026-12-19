'''
1011  Capacity to ship packages in D days
https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/description/

A conveyor belt has packages that must be shipped from one port to another within days days.

The ith package on the conveyor belt has a weight of weights[i]. Each day, we load the ship with packages on the conveyor belt (in the order given by weights). We may not load more weight than the maximum weight capacity of the ship.

Return the least weight capacity of the ship that will result in all the packages on the conveyor belt being shipped within days days.

Example 1:
Input: weights = [1,2,3,4,5,6,7,8,9,10], days = 5
Output: 15
Explanation: A ship capacity of 15 is the minimum to ship all the packages in 5 days like this:
1st day: 1, 2, 3, 4, 5
2nd day: 6, 7
3rd day: 8
4th day: 9
5th day: 10

Note that the cargo must be shipped in the order given, so using a ship of capacity 14 and splitting the packages into parts like (2, 3, 4, 5), (1, 6, 7), (8), (9), (10) is not allowed.

Example 2:
Input: weights = [3,2,2,4,1,4], days = 3
Output: 6
Explanation: A ship capacity of 6 is the minimum to ship all the packages in 3 days like this:
1st day: 3, 2
2nd day: 2, 4
3rd day: 1, 4

Example 3:
Input: weights = [1,2,3,1,1], days = 4
Output: 3
Explanation:
1st day: 1
2nd day: 2
3rd day: 3
4th day: 1, 1

Constraints:
1 <= days <= weights.length <= 5 * 10^4
1 <= weights[i] <= 500

Solution:
1. Binary Search
We use binary search between the heaviest item and the total weight.
For each middle capacity, we simulate how many days it would take.
If it fits within the allowed days, we try smaller; otherwise, we go larger.
https://youtu.be/R1MN07ZWZ9I?t=2920
Time: O(N * log(sum(weights) - max(weights))), Space: O(1)
'''
from typing import List

def shipWithinDays(weights: List[int], days: int) -> int:
    def days_to_ship(weights, capacity): # O(N)
        N = len(weights)
        days = 1
        tot = 0
        for i in range(N):
            w = weights[i]
            if tot + w > capacity:
                days += 1
                tot = w
            else:
                tot += w
        return days

    min_cap, max_cap = max(weights), sum(weights)
    lo, hi = min_cap, max_cap
    ans = hi

    while lo <= hi: # O(log (max_cap - min_cap))
        mid = lo + (hi - lo) // 2
        d = days_to_ship(weights, mid)

        if d <= days:
            ans = mid
            hi = mid-1
        elif d > days:
            lo = mid + 1

    return ans

def run_tests():
    tests = [([1,2,3,4,5,6,7,8,9,10], 5, 15),
             ([3,2,2,4,1,4], 3, 6),
             ([1,2,3,1,1], 4, 3),
    ]
    for test in tests:
        weights, days, ans = test[0], test[1], test[2]
        print(f"\nweights = {weights}")
        print(f"days = {days}")
        least_capacity = shipWithinDays(weights, days)
        print(f"Least weight capacity of the ship = {least_capacity}")
        passed = (ans == least_capacity)
        assert passed == True, f"Test case failed"
        print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()