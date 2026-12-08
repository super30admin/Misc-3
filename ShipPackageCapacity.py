class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            capacity = (left + right) // 2

            current_weight = 0
            days_needed = 1

            # Try shipping packages with the current capacity
            for weight in weights:
                if current_weight + weight > capacity:
                    days_needed += 1
                    current_weight = 0

                current_weight += weight

            # If we need too many days, increase the capacity
            if days_needed > days:
                left = capacity + 1
            else:
                right = capacity

        return left


# Explanation:
# I know the ship must carry at least the heaviest package, so that is my starting capacity.
# The maximum possible capacity is the sum of all package weights because then everything ships in one day.
# I use binary search to try different capacities between these two limits.
# For each capacity, I go through the packages in order and count how many days are needed.
# If the number of days is too high, I increase the capacity; otherwise, I try a smaller capacity.

# Time Complexity: O(n * log(sum(weights))) - I check all packages for each binary search attempt.
# Space Complexity: O(1) - I only use a few variables to track capacity, weight, and days.