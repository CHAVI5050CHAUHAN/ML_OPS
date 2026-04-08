class chatbook:
    
    __user_id = 1
    
    def __init__(self):
        #constructer
        self.username = ''
        self.password = ''
        self.loggedin = False
        self.menu()
    
    #Methods
    def menu(self):
        user_input = input("""Welocme to chatbook!! how do you want to proceed ?
                           1. Press 1 to sinup
                           2. Press 2 to signin
                           3. press 3 to write a messaage to friend
                           4. Press 4 to write post
                           5. Press any key to exit
                           -> """)
        
        if user_input == "1":
            self.signup()
        if user_input == "2":
            self.signin()
        if user_input == "3":
            self.sentmsg()
        if user_input == "4":
            self.post()
        else:
            exit()
        
        
    def signup(self):
        email = input("Enter you email/username ")
        pwd = input("Emter you password ")
        
        self.username = email
        self.password = pwd
        
        print ("You have successfully signes up")
        print("\n")
        self.menu()
        
    def signin(self):
        if self.username=='' and self.password=='':
           print ("Please signup first by pressing 1 ")
        else:
            uname = input("Enter the user name -> ")
            pwd = input("Enter the password-> ")
            
            if self.username == uname and self.password == pwd:
                print ("You have successfully loggedin to chatbook")
                self.loggedin = True
            else:
                print("Enter the correct credential")
            
        print("\n")
        self.menu() 
    
    
    def sentmsg(self):
        if self.username=='' and self.password=='':
           print ("Please signupp first by pressing 1 ")
        
        if self.loggedin == True:
            txt = input("Please enter your message here-> ")
            frnd = input("Whom you want to sent message: ")
        else:
            print(" Please enter the correct username and password!!")
        print("\n")
        self.menu()
        
    def post(self):
            if self.loggedin == True:
                txt = input("Enter your message here -> ")
                print("Do like sunbscride and share to my channel")
            else:
                print(" Please inter the correct username and password")
            print("\n")
            self.menu()
              
user1 = chatbook()