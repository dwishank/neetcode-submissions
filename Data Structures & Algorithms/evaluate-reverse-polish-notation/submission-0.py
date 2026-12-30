class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ship = []

        for i in tokens:
            if i in ("+", "-", "*", "/"):
                right = ship.pop()
                left = ship.pop()

                if i == "+":
                    res = right + left
                elif i == "-":
                    res = left - right
                elif i == "*":
                    res = left * right
                else:
                    res = int(left / right)      # rounds toward zero

                ship.append(res)
            else:
                ship.append(int(i))

        return ship[-1]