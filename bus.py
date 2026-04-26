class vehicle:
    def __init__(self,name,max_speed):

        self.name=name
        self.max_speed=max_speed

class bus(vehicle):
    pass

school_bus=bus("ac school bus",200)
print('the name of the bus is',school_bus.name,"the the max speed of the bus is",school_bus.max_speed)