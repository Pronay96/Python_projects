class Force:

    def __init__(self, m, g=9.8):
        self.mass = m
        self.acc_gravity = g

    def force_cal(self):
        force = self.mass * (self.acc_gravity ** 2)
        return force


f = Force(500)
print(f.mass)
print(f.acc_gravity)
print(f.force_cal())
