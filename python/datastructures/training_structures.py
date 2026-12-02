def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool: # 219 leetcode, dict/list
        last = {}
        for i, x in enumerate(nums): # - enumerate позволяет сразу получить элемент и индекс
            if x in last and i - last[x] <= k:
                return True
            last[x] = i
        return False

def majorityElement(self, nums: list[int]) -> int: # 169 leetcode, dict/list
        dictionary = {}
        for i in nums:
            dictionary[i] = dictionary.get(i, 0) + 1
        return max(dictionary, key = dictionary.get)