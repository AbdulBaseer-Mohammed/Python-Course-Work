class Instagram:
    def ___init__(self,username,password):
        self.__password = password
        self._post = []
        self.usernmae = username

def get_password(self):
    return self.__password

def set_password(self,newpassword):
    self.__password = newpassword

@property
def acces_post(self):
    return self._post

    @acces_post.setattr
    def access_post(self,newpost):
         self._post.append(newpost)

swati = Instagram("swatii123",'s@123')

print("Before update:",swati.username)
swati.username = "dhanasree"
print("After update:",swati.username)


print("Before update:",swati.get_password())
swati.seget_passwordt_url("functions.py")
print("After update:",swati.get_password())

print("Before update:", swati.access_post)
swati.access_post = "sunrise.pgn"
swati.access_post = "sunset.pgn"
swati.access_post = "beach.png"
print("After update:",swati.access_post)


        