class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        res = [0] * n
        stack = []
        prev_time = 0
        
        for log in logs:
            fn_id_str, typ, time_str = log.split(":")
            fn_id, time = int(fn_id_str), int(time_str)
            
            if typ == "start":
                if stack:
                    res[stack[-1]] += time - prev_time
                stack.append(fn_id)
                prev_time = time
            else:
                res[stack.pop()] += time - prev_time + 1
                prev_time = time + 1
                
        return res