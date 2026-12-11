class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = sorted(zip(position, speed), key=lambda pair: pair[0], reverse=True)
        for pos , spd in cars:
            t = (target - pos)/spd
            if not stack or t > stack[-1]:
                stack.append(t)
        return len(stack)