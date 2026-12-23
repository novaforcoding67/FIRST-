class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ops = []
        current = 1
        
        for num in target:
            while current < num:
                ops.append("Push")
                ops.append("Pop")
                current += 1
            ops.append("Push")
            current += 1
            
        return ops