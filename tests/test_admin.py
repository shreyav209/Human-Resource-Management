from msilib.schema import AdminExecuteSequence
import pytest,time
from selenium import webdriver
import sys
import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from pages.loginpage import LoginPage
from pages.adminpage import AdminPage


#testdata

username1 = 'Admin'
password1 ='admin123'

userrole='Admin'
employeename = 'James  Butler'
status ='Enabled'

newusername = 'James'
newpassword ='User@123'
confirmpassword ='User@123'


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
        # loginpage.doLogOut()

    def test_adminpage(self):
        adminpage = AdminPage(self.driver)
        time.sleep(3)
        adminpage.clickAdminMenu()
        time.sleep(10)

    def test_adduser(self):
        adminpage = AdminPage(self.driver)
        adminpage.getUserRole(userrole)
        time.sleep(2)
        adminpage.getEmployeeName(employeename)
        time.sleep(10)
        adminpage.getStatus(status)
        time.sleep(3)
        adminpage.getUserName(newusername)
        time.sleep(2)
        adminpage.save_screenshot('debug.png')
        adminpage.getPassword(newpassword)
        adminpage.getConfirmPassword(confirmpassword)
        time.sleep(3)
        adminpage.clickSave()
        time.sleep(20)

    def test_searchuser(self):
        adminpage = AdminPage(self.driver)
        adminpage.getUserName(newusername)
        adminpage.getUserRole(userrole)
        adminpage.getEmployeeName(employeename)
        adminpage.getStatus(status)
        time.sleep(10)
        adminpage.save_screenshot('debug.png')
        time.sleep(10)

    def test_validsearcheduser(self):
        adminpage = AdminPage(self.driver)
        details = adminpage.get_search_result_details()
        print(details)

        assert details["newusername"] == newusername
        assert details["userrole"] == userrole
        assert details["employeename"] == employeename
        assert details["status"] == status

    def test_deleteuser(self):
        adminpage = AdminPage(self.driver)
        adminpage.deleteUser()
        adminpage.save_screenshot('debug1.png')


