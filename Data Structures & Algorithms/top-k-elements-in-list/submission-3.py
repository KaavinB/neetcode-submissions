class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for num in nums:
            count[num] += 1

        bucket = [[] for _ in range(len(nums) + 1)]
        
        for element, counter in count.items():
            bucket[counter].append(element)
        
        answer = []

        for i in range(len(bucket) - 1, -1, -1):
            for num in bucket[i]:
                answer.append(num)

                if len(answer) == k:
                    return answer