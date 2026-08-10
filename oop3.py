class User:
    count =0
    def __init__(self,name,email,password):
        self.name=name
        self.email=email
        self.password=password
        User.count +=1

    def get_info(self):
        print(f"Name: {self.name}, Email: {self.email}")
        return self.name, self.email

    def match_password(self, password):
        if self.password == password:
            return True
        else:
            return False

u1 = User("Sam","Sam@mail.com","sam123")
u2 = User("Ram","Ram@mail.com","ram123")
u3 =User("Sama","Sama@mail.com","sama@123")
users = [u1, u2,u3]
    
class Login(User):
    @staticmethod
    def authenticate(email,password):
        found = False
        for user in users:
            if user.email ==email and user.match_password(password):
                found =True
        if found:
            print("logged in")
        else:
            print("invalid")
             
      
email = input("Enter the email:") 
password = input("Enter the password: ")
Login.authenticate(email,password)

