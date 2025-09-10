import time
from select import select
from selenium.webdriver.common.by import By
from utils.BaseClass import BaseClass
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class AdminPage(BaseClass):

    menu = (By.XPATH,"//li[@class='oxd-main-menu-item-wrapper']")
    userManagement = (By.XPATH,"//span[@class='oxd-topbar-body-nav-tab-item']")
    userDropdown = (By.XPATH,"//ul[@class='oxd-dropdown-menu']")

    addUser = (By.XPATH, "//button[contains(@class,'oxd-button--secondary') and @type='button']")
    userRole = (By.XPATH,"//label[text()='User Role']/following::div[@class='oxd-select-text oxd-select-text--active'][1]")  #tie your locator to the label text.
    selectUserRole ="//div[@role='option']//span[normalize-space(text())='{}']"

    employeeName = (By.XPATH, "//input[@placeholder='Type for hints...']")
    employeeName_dropdown ="//div[@role='listbox']//span[text()='{}']"
    status = (By.XPATH,"//label[text()='Status']/following::div[@class='oxd-select-text oxd-select-text--active'][1]")
    statusOption =  "//div[@role='option']//span[text()='{}']"
    print('statusOption:',statusOption)


    username = (By.XPATH, "//label[text()='Username']/../following-sibling::div/input")
    password = (By.XPATH, "//label[text()='Password']/../following-sibling::div/input")
    confirmpassword = (By.XPATH, "//label[text()='Confirm Password']/../following-sibling::div/input")
   
    saveButton = (By.XPATH,"//button[normalize-space()='Save']")

    searchButton = (By.XPATH,"//button[normalize-space()='Search']")

    resultUsername = (By.XPATH, "//div[@class='oxd-table-card'][1]//div[@role='cell'][2]")
    resultUserRole = (By.XPATH, "//div[@class='oxd-table-card'][1]//div[@role='cell'][3]")
    resultEmployeeName   = (By.XPATH, "//div[@class='oxd-table-card'][1]//div[@role='cell'][4]")
    resultStatus   = (By.XPATH, "//div[@class='oxd-table-card'][1]//div[@role='cell'][5]")

    deleteButton = (By.XPATH,"//button[@class='oxd-icon-button oxd-table-cell-action-space']//i[@class='oxd-icon bi-trash']")

    # Functions    
    def __init__(self, driver):
        super().__init__(driver) 

    def clickAdminMenu(self):
        self.do_click(self.menu)
        self.do_click(self.userManagement)
        self.do_click(self.userDropdown)
        # self.do_click(self.addUser)

    def getUserRole(self, expected_value):
        self.do_click(self.userRole)
        locator = (By.XPATH, self.selectUserRole.format(expected_value))
        print('getUserRole:',locator)
        time.sleep(5)
        self.do_click(locator)

    def getEmployeeName(self,employeeName):
        self.do_send_keys(self.employeeName,employeeName)
        dropdown_locator = (By.XPATH, self.employeeName_dropdown.format(employeeName))
        print('getEmployeeName:',dropdown_locator)
        self.do_click(dropdown_locator)

    def getStatus(self,expected_status):
        self.do_click(self.status)
        status_locator = (By.XPATH, self.statusOption.format(expected_status))
        print('getStatus:',status_locator)
        # print(self.driver.page_source)
        time.sleep(5)
        self.do_click(status_locator)


    def getUserName(self, username):
        element = WebDriverWait(self.driver, 15).until(
            ec.visibility_of_element_located(self.username)
        )
        element.clear()
        element.send_keys(username)

    def getPassword(self, password):
        element = WebDriverWait(self.driver, 15).until(
            ec.visibility_of_element_located(self.password)
        )
        element.clear()
        element.send_keys(password)

    def getConfirmPassword(self, confirmpassword):
        element = WebDriverWait(self.driver, 15).until(
            ec.visibility_of_element_located(self.confirmpassword)
        )
        element.clear()
        element.send_keys(confirmpassword)

    def clickSave(self):
        self.do_click(self.saveButton)

    def get_search_result_details(self):
        username = self.get_element_text(self.resultUsername)
        role     = self.get_element_text(self.resultUserRole)
        employeename = self.get_element_text(self.resultEmployeeName)
        status   = self.get_element_text(self.resultStatus)
        print(username)
        print(role)
        print(employeename)
        print(status)
        self.do_click(self.searchButton)
        return {"username": username, "role": role, "employeename" : employeename,"status": status}

    def deleteUser(self):
        self.do_click(self.deleteButton)







        


    
