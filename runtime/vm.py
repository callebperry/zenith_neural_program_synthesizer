class VirtualMachine:
    def __init__(self):
        self.stack = []

    def execute(self, bytecode):
        for instr in bytecode.split():
            if instr.isdigit():
                self.stack.append(int(instr))
            elif instr == "ADD":
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a + b)
        return self.stack[-1]
