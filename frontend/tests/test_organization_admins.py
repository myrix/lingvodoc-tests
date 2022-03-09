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

def test_add_organization():
    logout()
    login(admin, password)
    click_submenu_command(admin_name, 'Organizations')
    time.sleep(2) #do not remove
    waitForXpath("//button[text() = 'Add organization']").click()
    #TBD: add organization name, About info
    click_button_in_dialog('Cancel')

def test_requests_organization_admins():
    #Administrator->Requests
    click_submenu_command(admin_name, 'Requests')
    #make active Organization admins
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='item' and text() = 'Organization admins']").click()
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='active item' and text() = 'Organization admins']")
    #verify table header
    waitForXpath("//th[text()='User']") #478

#TBD: 
# add organization
# Become a member #629
# Become an administrator
# Accept a request
# verify accepted Admin in Members and in Administrators columns 
# delete the created organization




