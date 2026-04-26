class bird:
    def __init__(self):
        print("BIRD READY")

    def whoisthis(self):
        print("I AM BIRD")   

    def swim(self):
        print("swim") 

class pegquin(bird):

    def __init__(self):
        super().__init__()
        print("PEGQUIN READY")

    def whoisthis(self):
        print("I AM PEGQUIN")   

    def run(self):
        print("RUN") 

peggy=pegquin()
peggy.whoisthis()
peggy.swim()
peggy.run()        
           