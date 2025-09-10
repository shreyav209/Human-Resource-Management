import pytest,time
from selenium import webdriver
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pages.loginpage import LoginPage

#testdata

username1 = 'Admin'
password1 ='admin123'

username2 = 'Admin1'
password2 ='admin123'

username3 = 'Admin'
password3 ='admin123456'

username4 = ''
password4 ='admin123456'

username5 = 'Admin'
password5 =''


@pytest.mark.usefixtures('browser_setup')  #browser invocation fixture is called
class TestLogin:

    def test_validcase(self):
        self.driver.get(self.urls["login"])  
        loginpage = LoginPage(self.driver) 
        time.sleep(3)
        loginpage.getUserName(username1)
        loginpage.getPassword(password1)
        loginpage.doSignIn()
        time.sleep(3)
        loginpage.doLogOut()

    def test_invalidusername(self):
        self.driver.get(self.urls["login"])  
        loginpage = LoginPage(self.driver) 
        time.sleep(3)
        loginpage.getUserName(username2)
        loginpage.getPassword(password2)
        loginpage.doSignIn()
        time.sleep(3)    
        errormessage = loginpage.getErrorMessage()   
        assert errormessage == 'Invalid credentials'

    def test_invalidpassword(self):
        self.driver.get(self.urls["login"])  
        loginpage = LoginPage(self.driver) 
        time.sleep(3)
        loginpage.getUserName(username3)
        loginpage.getPassword(password3)
        loginpage.doSignIn()
        time.sleep(3)        
        errormessage = loginpage.getErrorMessage()   
        assert errormessage == 'Invalid credentials'

    def test_blankusername(self):
        self.driver.get(self.urls["login"])  
        loginpage = LoginPage(self.driver) 
        time.sleep(3)
        loginpage.getUserName(username4)
        loginpage.getPassword(password4)
        loginpage.doSignIn()
        time.sleep(3)        
        errormessage = loginpage.getRequiredErrorMessage()   
        assert errormessage == 'Required'


    def test_blankpassword(self):
        self.driver.get(self.urls["login"])  
        loginpage = LoginPage(self.driver) 
        time.sleep(3)
        loginpage.getUserName(username5)
        loginpage.getPassword(password5)
        loginpage.doSignIn()
        time.sleep(3)        
        errormessage = loginpage.getRequiredErrorMessage()   
        assert errormessage == 'Required'