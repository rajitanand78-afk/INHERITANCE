class person:
    def __init__(self,idnum,name):
        self.idnum=idnum
        self.name=name

    def display(self):
        print(self.idnum,self.name) 


class emplyoee(person):

    def __init__(self,name,idnum,post,salary):
        
        self.post=post
        self.salary=salary

        person.__init__(self,idnum,name)

a=emplyoee('RAVI',823927,"HR",15250)
a.display()        


