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

def test_dictionaries_organizations():
    logout()
    login(admin, password)

    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]/div[text() = 'Dashboard']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]//a[text() = 'Dictionaries']"))).click()
    dictionary = u'Russian-Karelian dictionary, 1908, compiled by teacher Svyatoozer school of M. D. Georgievskiy'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//div[text() = '" + dictionary + "']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//div[contains(@class, 'menu transition visible')]//span[text() = 'Organizations...']"))).click()
    #verify dialog opens
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Organizations')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Linked organizations: none.')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//span[text() = 'The V. V. Vinogradov Russian Language Institute of the Russian Academy of Sciences']")))

def test_organizations_request_link():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Request link']"))).click()
    #TBD:verify  text of success message
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'message')]")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Link requested']")))

def test_organizations_close():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()

def test_requests_reject_request():
    #Administrator->Requests
    admin_name = u'Администратор'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'right menu')]/div[contains(@class, 'top_menu')]/div[text() = '" + admin_name + "']"))).click()    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]//a[text() = 'Requests']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//tbody//td[text() = 'System Administrator']")))
    #TBD: add more verification points (header, table, etc)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//tbody//td//button[text() = 'Reject']"))).click()    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'message')]")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Request rejected successfully')]")))

def test_requests_accept_request():
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]/div[text() = 'Dashboard']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]//a[text() = 'Dictionaries']"))).click()
    dictionary = u'Russian-Karelian dictionary, 1908, compiled by teacher Svyatoozer school of M. D. Georgievskiy'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//div[text() = '" + dictionary + "']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//div[contains(@class, 'menu transition visible')]//span[text() = 'Organizations...']"))).click()
    #verify dialog opens
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Organizations')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Linked organizations: none.')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//span[text() = 'The V. V. Vinogradov Russian Language Institute of the Russian Academy of Sciences']")))
    #request link
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Request link']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'message')]")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to:')]/../div[1]//button[text() = 'Link requested']")))
    #close dialog
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()
    #Administrator->Requests
    admin_name = u'Администратор'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'right menu')]/div[contains(@class, 'top_menu')]/div[text() = '" + admin_name + "']"))).click()    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]//a[text() = 'Requests']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//tbody//td[text() = 'System Administrator']")))
    #Click Accept
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//tbody//td//button[text() = 'Accept']"))).click()    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'message')]")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Request accepted successfully')]")))
    #verification
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]/div[text() = 'Dashboard']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'top_menu')]//a[text() = 'Dictionaries']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//div[text() = '" + dictionary + "']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'active tab')]//div[contains(@class, 'menu transition visible')]//span[text() = 'Organizations...']"))).click()
    #verify dialog opens
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'Organizations')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Organizations available to link to: none.')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//span[contains(text(), 'Linked organizations:')]/../div[1]//span[text() = 'The V. V. Vinogradov Russian Language Institute of the Russian Academy of Sciences']")))