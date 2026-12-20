class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1

        max_left = height[l]
        max_right = height[r]

        answer = 0

        while l < r:
            if height[l] < height[r]:
                l += 1
                max_left = max(height[l], max_left)
                answer += max_left - height[l]
            
            else:
                r -= 1
                max_right = max(height[r], max_right)
                answer += max_right - height[r]
        
        return answer