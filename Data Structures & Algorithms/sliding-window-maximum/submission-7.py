class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        q = collections.deque()
        res = []

        for r in range(len(nums)):

            # Remove elements outside the window
            while q and q[0] <= r-k:
                q.popleft()

            # Remove smaller elements from the back
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            q.append(r)

            # Window is ready
            if r >= k-1:
                res.append(nums[q[0]])

        return res