class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter_dict = defaultdict(int)

        for num in nums:
            counter_dict[num] += 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for value, occurences in counter_dict.items():
            bucket[occurences].append(value)
        
        answer = []

        for i in range(len(bucket) - 1, -1, -1):
            for num in bucket[i]:
                answer.append(num)

                if len(answer) == k:
                    return answer