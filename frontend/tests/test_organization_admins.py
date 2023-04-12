#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *

date_stamp = str(datetime.datetime.now())[-4:]
org_name = 'AutoTest Название Организации' + date_stamp
org_about = 'AutoTest Об Организации' + date_stamp
org_name_en = 'AutoTest Organization name' + date_stamp
org_about_en = 'AutoTest About info' + date_stamp

def test_add_org_cancel():
    logout()
    login(admin, password)
    click_submenu_command(admin_name, 'Organizations')
    time.sleep(2) #do not remove
    waitForXpath("//button[text() = 'Add organization']").click()
    click_button_in_dialog('Cancel')

def test_add_org_en_ru():
    waitForXpath("//button[text() = 'Add organization']").click()
    #add organization name, About info #618
    set_text("//div[contains(@class, 'visible active lingvo-modal2')]//input", org_name)
    #add About info
    set_text("//div[contains(@class, 'visible active lingvo-modal2')]//textarea", org_about)
    #add name  - English version for the added organization
    waitForXpath("(//button[text()='Add translation'])[1]").click()
    set_text("(//div[contains(@class,'ui fluid')]//input)[2]", org_name_en)
    #add about  - English version for the added organization
    waitForXpath("(//button[text()='Add translation'])[2]").click()
    set_text("(//textarea[@rows='2'])[2]", org_about_en)
    time.sleep(1)
    click_button_in_dialog('Save')
    #verify the created organization
    waitForXpath("//table//div[text() = '" + org_name_en + "']")
    waitForXpath("//table//div[text() = '" + org_about_en + "']")

def test_become_an_admin():
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td//button[text() = 'Become an administrator']").click() #629
    #TBD: verify message

def test_become_a_member():
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td//button[text() = 'Become a member']").click() #629
    #TBD: verify message

def test_requests_org_admins():
    #Administrator->Requests
    click_submenu_command(admin_name, 'Requests')
    #make active Organization admins
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='item' and text() = 'Organization admins']").click()
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='active item' and text() = 'Organization admins']")
    #verify table header
    waitForXpath("//th[text()='User']") #478
    #accept request to become an administrator
    waitForXpath("//div[contains(@class, 'active tab')]//tbody//td[text() = 'System Administrator']")
    #Click Accept
    waitForXpath("//div[contains(@class, 'active tab')]//td//div[@class = 'header' and text() = '" + org_name_en + "']/../../../..//button[text() = 'Accept']").click()    
    waitForXpath("//div[contains(@class,'message')]", 10)
    waitForXpath("//div[contains(text(),'Request accepted successfully')]", 10)

def test_request_org_member():
    #make active Organization users
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='item' and text() = 'Organization users']").click()
    #Click Accept
    waitForXpath("//div[contains(@class, 'active tab')]//td//div[@class = 'header' and text() = '" + org_name_en + "']/../../../..//button[text() = 'Accept']").click()    
    waitForXpath("//div[contains(@class,'message')]", 10)
    waitForXpath("//div[contains(text(),'Request accepted successfully')]", 10)

def test_accepted_admin_request():
    click_submenu_command(admin_name, 'Organizations')
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td//span[text()='You are an administrator']")
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td[4]//div[text()='Администратор']")

def test_accepted_member_request():
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td//span[text()='You are a member']")
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td[3]//div[text()='Администратор']")
    waitForXpathDisappear("//div[contains(text(), 'Request accepted successfully.')]", 20)

def test_delete_org():
    waitForXpath("//div[text() = '" + org_name_en + "']/../..//td//button[@title = 'Delete']").click()
    time.sleep(1)
    #confirm
    click_button_in_dialog('Yes')
    time.sleep(1)
    # Wait for confirmation message before checking
    waitForXpath("//div[contains(text(), 'Successfully deleted organization \"" + org_name_en + "\".')]", 30)
    time.sleep(1)
    # Wait for organization to disappear from the table
    waitForXpathDisappear("//tr/td/div[text() = '" + org_name_en + "']", 30)

#https://github.com/ispras/lingvodoc-react/issues/442
def test_delete_org_nonadmin():
    del_btn = "//button[contains(@class, 'lingvo-button-org-delete')]"
    waitForXpath(del_btn)  # check it for admin
    logout()
    login(username)
    cdriver().get(server_url + '/organizations')
    time.sleep(2)
    can_del = get_element(del_btn)
    assert not can_del, "'Delete organization' button is accessible for non-admin user"

#TBD: switch to Rus and verify Russian localization for organization (name and about)
