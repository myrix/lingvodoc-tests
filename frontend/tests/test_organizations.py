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

dictionary = u'Dictionaryof Sary-Yughur language (Draft)'
def test_dictionaries_organizations():
    logout()
    login(admin, password)
    click_menu('Dashboard')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a").click()
    waitForXpath("//div[contains(@class, 'active tab')]//div[text() = '" + dictionary + "']", 15).click()
    waitForXpath("//div[contains(@class, 'active tab')]//div[contains(@class, 'menu transition visible')]//span[text() = 'Organizations...']", 15).click()
    #verify dialog opens
    waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Organizations')]")
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Linked organizations: none.')]")
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//span[text() = 'The V. V. Vinogradov Russian Language Institute of the Russian Academy of Sciences']")

def test_organizations_request_link():
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Request link']").click()
    #TBD:verify  text of success message
    waitForXpath("//div[contains(@class,'message')]", 10)
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Link requested']", 10)

def test_organizations_close():
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']").click()

def test_requests_reject_request():
    #Administrator->Requests
    admin_name = u'Администратор'
    waitForXpath("//div[contains(@class, 'right menu')]/div[contains(@class, 'top_menu')]/div[text() = '" + admin_name + "']").click()    
    waitForXpath("//div[contains(@class, 'top_menu')]//a[text() = 'Requests']", 10).click()
    waitForXpath("//div[contains(@class, 'active tab')]//tbody//td[text() = 'System Administrator']")
    #TBD: add more verification points (header, table, etc)
    waitForXpath("//div[contains(@class, 'active tab')]//tbody//td//button[text() = 'Reject']").click()    
    waitForXpath("//div[contains(@class,'message')]", 10)
    waitForXpath("//div[contains(text(),'Request rejected successfully')]", 10)

def test_requests_accept_request():
    open_initial_page()
    click_menu('Dashboard')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a", 8).click()
    waitForXpath("//div[contains(@class, 'active tab')]//div[text() = '" + dictionary + "']", 15).click()
    waitForXpath("//div[contains(@class, 'active tab')]//div[contains(@class, 'menu transition visible')]//span[text() = 'Organizations...']", 15).click()
    #verify dialog opens
    waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Organizations')]")
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Linked organizations: none.')]")
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//span[text() = 'The V. V. Vinogradov Russian Language Institute of the Russian Academy of Sciences']")
    #request link
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Request link']").click()
    waitForXpath("//div[contains(@class,'message')]", 10)
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Link requested']", 10)
    #close dialog
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']").click()
    #Administrator->Requests
    admin_name = u'Администратор'
    waitForXpath("//div[contains(@class, 'right menu')]/div[contains(@class, 'top_menu')]/div[text() = '" + admin_name + "']").click()    
    waitForXpath("//div[contains(@class, 'top_menu')]//a[text() = 'Requests']", 10).click()
    waitForXpath("//div[contains(@class, 'active tab')]//tbody//td[text() = 'System Administrator']")
    #Click Accept
    waitForXpath("//div[contains(@class, 'active tab')]//tbody//td//button[text() = 'Accept']").click()    
    waitForXpath("//div[contains(@class,'message')]", 10)
    waitForXpath("//div[contains(text(),'Request accepted successfully')]", 10)
    #verification
    open_initial_page()
    click_menu('Dashboard')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a", 8).click()
    waitForXpath("//div[contains(@class, 'active tab')]//div[text() = '" + dictionary + "']", 15).click()
    waitForXpath("//div[contains(@class, 'active tab')]//div[contains(@class, 'menu transition visible')]//span[text() = 'Organizations...']", 15).click()
    #verify dialog opens
    waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Organizations')]")
    waitForXpath("//div[contains(@class,'visible active')]//span[contains(text(), 'Linked organizations:')]/../div[1]//span[text() = 'The V. V. Vinogradov Russian Language Institute of the Russian Academy of Sciences']")