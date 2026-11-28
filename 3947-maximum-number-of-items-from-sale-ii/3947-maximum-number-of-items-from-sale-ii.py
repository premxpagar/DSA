
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key=lambda x: x[1])

        max_factor = max(f for f, p in items)

        freq = [0] * (max_factor + 1)
        for factor, price in items:
            freq[factor] += 1

        # Count how many item types have factors divisible by each factor
        for f in range(1, max_factor + 1):
            for j in range(f * 2, max_factor + 1, f):
                freq[f] += freq[j]

        min_price = items[0][1]
        ans = 0

        # Buy the copies that provide one free item
        for factor, price in items:
            if price > 2 * min_price:
                break

            gain = freq[factor] - 1
            take = min(gain, budget // price)

            ans += take * 2
            budget -= take * price

        # Spend the remaining budget on the cheapest item
        ans += budget // min_price

        return ans
