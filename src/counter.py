class ModuloCounter:
    def __init__(self, modulus: int, state: int = 0):
        if type(modulus) is not int or modulus < 1: raise ValueError("modulus must be a positive integer")
        if type(state) is not int or not 0 <= state < modulus: raise ValueError("state must be in [0, modulus)")
        self.modulus=modulus; self.state=state
    def tick(self, enable: bool=True, reset: bool=False) -> int:
        if reset: self.state=0
        elif enable: self.state=(self.state+1)%self.modulus
        return self.state
if __name__=="__main__":
 c=ModuloCounter(4); print([c.tick() for _ in range(6)])
