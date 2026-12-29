class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        dark = 0
        curr = 0

        for i in range(n):
            curr += diff[i]

            if curr == 0:
                dark += 1
            else:
                ans += (dark + 2) // 3
                dark = 0

        ans += (dark + 2) // 3
        return ans