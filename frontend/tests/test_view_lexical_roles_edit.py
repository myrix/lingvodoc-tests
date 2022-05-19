#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config # pylint: disable=unused-import
from config import *

user_01 = 'Абубакирова Лидия Фатиховна'
user_02 = 'Анна Владимировна Дыбо'
user_03 = 'Безенова Мария Петровна'

#https://github.com/ispras/lingvodoc-react/issues/204
def test_roles_edit_order():
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/2774/31/perspective/2774/35/view")
    time.sleep(5)
    waiting_for_table_to_appear()
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[2]/span[contains(text(),'roles...')]")
    element.click()
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[text() = 'Role']", 10)
    #verify the order of users
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user_01 + "']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[3][text() = '" + user_02 + "']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[4][text() = '" + user_03 + "']")
    #modify role for a user (deactivate)
    waitForXpath("//div[contains(@class,'visible active')]//tbody//tr[1]//td[3]//div[contains(@class,'checked fitted toggle')]").click()
    time.sleep(1) #do not remove
    #verify option is OFF
    waitForXpathDisappear("//div[contains(@class,'visible active')]//tbody//tr[1]//td[3]//div[contains(@class,'checked fitted toggle')]", 10)
    #verify the order has not been changed
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user_01 + "']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[3][text() = '" + user_02 + "']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[4][text() = '" + user_03 + "']")
    #modify role for a user again (activate)
    waitForXpath("//div[contains(@class,'visible active')]//tbody//tr[1]//td[3]//div[contains(@class,'fitted toggle')]").click()
    time.sleep(1) #do not remove
    #verify the option is ON
    waitForXpath("//div[contains(@class,'visible active')]//tbody//tr[1]//td[3]//div[contains(@class,'checked fitted toggle')]", 10)
    #verify the order has not been changed
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user_01 + "']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[3][text() = '" + user_02 + "']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[4][text() = '" + user_03 + "']")
