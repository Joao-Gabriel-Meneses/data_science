class CountingClicker:
    def __init__(self,count = 0):
        self.count = count
    
    def __repr__(self):
        return f"CountingClicker(count={self.count})"

    def click(self, num_times = 1):
        """Click the clicker some number of times."""
        self.count += num_times

    def read(self):
        return self.count

    def reset(self):
        self.count = 0


clicker1 = CountingClicker()
assert clicker1.read() == 0, "clicker should start with count 0"
clicker1.click()
clicker1.click()
assert clicker1.read() == 2, "after 2 clicks"
clicker1.reset()
assert clicker1.read() == 0, "clicker should be reseted"

#subclass
class NoResetableClicker(CountingClicker):
    #same functions from father except that reset() doesnt do anything
    def reset(self):
        pass

clicker2 = NoResetableClicker()
assert clicker2.read() == 0, "clicker should start with count 0"
clicker2.click()
assert clicker2.read() == 1, "after 1 clicks"
clicker2.reset()
assert clicker2.read() == 1, "clicker shouldnt reset"
