class MinStack:

    def __init__(self):
        self._stack = list()
        self._min = list()

    def push(self, val: int) -> None:
        self._stack.append(val)
        if self._min == [] or self._min[-1] >= val:
            self._min.append(val)

    def pop(self) -> None:
        deleted_val = self._stack.pop()
        if self._min[-1] == deleted_val:
            self._min.pop()
        return deleted_val

    def top(self) -> int:
        return self._stack[-1]
        

    def getMin(self) -> int:
        return self._min[-1]
