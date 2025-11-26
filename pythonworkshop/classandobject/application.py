class Application:
    def __init__(self,application_name,category,company,app_size,no_of_users,rating):
        self.application_name=application_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.rating=rating

    def signup(self):
        print(f"signup done {self.application_name}")

    def login(self):
        print(f"welcome to application {self.application_name}")

    def logout(self):
        print(f"Thank you for using {self.application_name}")

    def info(self):
        print(f" application_name :{self.application_name}\n category :{self.category}\n company :{self.company}\n app_size :{self.app_size}\n no_of_users :{self.no_of_users}\n rating :{self.rating}\n")

app1=Application("Instagram","social media","meta",42.47,1000,4.4)
app2=Application("Facebook","social media","meta",50.47,1200,4.5)
app3=Application("Whatsapp","social media","meta",48.47,10000,4.7)

app1.signup()
app1.login()
app1.logout()

app2.signup()
app2.login()
app2.logout()

app3.signup()
app3.login()
app3.logout()

app1.info()
app2.info()
app3.info()



