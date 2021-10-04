#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_initial_page():
    #verify available menues
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = 'Languages databases']")
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = 'Tools']", 3)
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = 'Dashboard']", 3)    
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = 'Grants']", 3)
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = 'Lingvodoc creators']", 3)
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = 'Support']", 3)

def test_submenu_langauage_db():
    click_menu('Languages databases')
    #verify submenus
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Language corpora']", 3)

def test_submenu_tools():
    config.driver.back()
    time.sleep(1)
    click_menu('Tools')
    #verify submenus
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Maps']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Search']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Storage']", 3)
    assert_equal(len(get_elements("//div[@class = 'img-block']//p[text() = 'Distance map']")), 0, "Distance map should not be available for non-admin user") #388 
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Languages']", 3)

def test_submenu_dashboard():
    config.driver.back()
    time.sleep(1)
    click_menu('Dashboard')
    #verify submenus
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Create dictionary']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Create corpus']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Corpora']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Import Dialeqt dictionary']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Import Starling dictionaries']", 3)

def test_submenu_grants():
    config.driver.back()
    time.sleep(1)
    click_menu('Grants')
    #verify submenus
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Grants']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Off-grant projects']", 3) #extra space in class

def test_submenu_authors():
    config.driver.back()
    time.sleep(1)
    click_menu('Lingvodoc creators')

def test_submenu_support():
    config.driver.back()
    time.sleep(1)
    click_menu('Support')
    #verify submenus
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Help']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Support@Telegram']", 3)
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Version']", 3)
    assert_equal(len(get_elements("//div[@class = 'img-block']//p[text() = 'Desktop']")), 0, "Desktop should not be found")
    

#TBD: logout, verify no Dashboard

