from selenium.webdriver.common.by import By
from utils.BaseClass import BaseClass

class LoginPage(BaseClass):

    userName = (By.NAME, 'username')
    password = (By.NAME, 'password')
    signIn = (By.XPATH,'//button[@type="submit"]')
    logOut = (By.CLASS_NAME,"oxd-userdropdown-tab")
    logoutMenu =(By.XPATH,"//a[text()='Logout']")
    errorMessage = (By.XPATH,"//p[contains(@class,'oxd-alert-content-text')]")
    errorLabel = (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")

 # call BaseClass constructor to set driver
    def __init__(self, driver):
        super().__init__(driver) 

    def getUserName(self, username):
        self.do_send_keys(self.userName, username)

    def getPassword(self, password):
        self.do_send_keys(self.password, password)

    def doSignIn(self):
        self.do_click(self.signIn)

    def doLogOut(self):
        self.do_click(self.logOut)
        self.do_click(self.logoutMenu)

    def getErrorMessage(self):
        return self.get_element_text(self.errorMessage)

    def getRequiredErrorMessage(self):
        return self.get_visible_text(self.errorLabel)


#    oxd-text oxd-text--span oxd-input-field-error-message oxd-input-group__message

