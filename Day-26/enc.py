class ProfileStatus:
    def __init__(self):
        self.__foryou = ''
        self.__forconnections = ''
        self.foreveryone = ''

def get_url(self):
    return self._foryou

def set_url(self,url):
    self._foryou = url

@property
def giveaccess(self):
    return self._forconnection

@giveaccess.setter
def giveaccess(self,url):
    self._forconnection = url

user = ProfileStatus()

print("Before update:",user.foreveryone)
user.foreveryone = "python.png"
print("After update:",user.foreveryone)


print("Before update:",user.get_url())
user.set_url("functions.py")
print("After update:",user.get_url())

print("Before update:",user.giveaccess)
user.giveaccess = "java.png"
print("After update:",user.giveaccess)




    
