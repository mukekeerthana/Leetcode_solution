from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque((cnt, i == k) for i, cnt in enumerate(tickets))
        t = 0
        while q:
            rem, is_target = q.popleft()
            t += 1
            rem -= 1
            if rem == 0:
                if is_target:
                    return t
            else:
                q.append((rem, is_target))
        return t
        
        
        