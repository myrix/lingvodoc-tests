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

lingvodoc_text_01 = 'LingvoDoc is a linguistic platform.'
lingvodoc_text_02 = '(for example, Eastern Mansi) as well as those that are in danger of extinction (that is, languages that have no more than 10 speakers over 60 years old left).'
lingvodoc_text_03 = 'A chance for many researchers to work simultaneously and independently'
lingvodoc_text_04 = 'User options for working with dictionaries'
lingvodoc_text_05 = 'Follow the link to learn more about using these options:'

lingvodoc_text_01_rus = 'Это ЛингвоДок. Лингвистическая платформа.' #567
lingvodoc_text_02_rus = 'Например, восточно-мансийский, и те, которые находятся под угрозой исчезновения (осталось не более 10 носителей старше 60 лет).'
lingvodoc_text_03_rus = 'Одновременная и независимая работа многих исследователей'
lingvodoc_text_04_rus = 'Работа со словарями'
lingvodoc_text_05_rus = 'Подробнее о применении этих опций в '

def test_initial_page():
    #verify available menues
    waitForXpath("//label[text() = 'Languages databases']")
    waitForXpath("//label[text() = 'Tools']", 3)
    waitForXpath("//label[text() = 'Dashboard']", 3)    
    waitForXpath("//label[text() = 'Grants']", 3)
    waitForXpath("//label[text() = 'Lingvodoc creators']", 3)
    waitForXpath("//label[text() = 'Support']", 3)

def test_lingvodoc_01():
    #verify additional text on the default page
    waitForXpath("//h2[text() = '" + lingvodoc_text_01 + "']")
    waitForXpath("//div[text() = '" + lingvodoc_text_02 + "']")
    waitForXpath("//div[text() = '" + lingvodoc_text_03 + "']")
    #expand opportunities
    waitForXpath("//div[text() = '" + lingvodoc_text_04 + "']")
    waitForXpath("//div[text() = '" + lingvodoc_text_04 + "']/i").click()
    waitForXpath("//div[text() = '" + lingvodoc_text_04 + "']//following-sibling::div[contains(@class, 'active lingvo-main-block__opportunities-list-content')]//li")
    #verify link to wiki
    waitForXpath("//div[text() = '" + lingvodoc_text_05 + "']/a[@href = 'https://github.com/ispras/lingvodoc-react/wiki']")

def test_submenu_langauage_db():
    click_menu('Languages databases')
    #verify submenus
    waitForXpath("//a/label[text() = 'Dictionaries']", 3)
    waitForXpath("//a/label[text() = 'Language corpora']", 3)

def test_submenu_tools():
    config.driver.back()
    time.sleep(1)
    click_menu('Tools')
    #verify submenus
    waitForXpath("//a/label[text() = 'Map of the languages and dialects']", 3)
    waitForXpath("//a/label[text() = 'Search and map’s creating']", 3)
    waitForXpath("//a/label[text() = 'Library of linguistic maps']", 3)
    waitForXpath("//a/label[text() = 'Edit of the dialects classification']", 3)
    assert_equal(len(get_elements("//a/label[text() = 'Language genetic proximity map']")), 0, "Distance map should not be available for non-admin user") #388
    assert_equal(len(get_elements("//a/label[text() = 'Edit translations']")), 0, "Edit interface translations should not be found") #538

def test_submenu_dashboard():
    config.driver.back()
    time.sleep(1)
    click_menu('Dashboard')
    #verify submenus
    waitForXpath("//a/label[text() = 'Dictionaries']", 3)
    waitForXpath("//a/label[text() = 'Create dictionary']", 3)
    waitForXpath("//a/label[text() = 'Create corpus']", 3)
    waitForXpath("//a/label[text() = 'Corpora']", 3)
    waitForXpath("//a/label[text() = 'Import Dialeqt dictionary']", 3)
    waitForXpath("//a/label[text() = 'Import Excel and Starling dictionaries']", 3)

def test_submenu_grants():
    config.driver.back()
    time.sleep(1)
    click_menu('Grants')
    #verify submenus
    waitForXpath("//a/label[text() = 'Grants']", 3)
    waitForXpath("//a/label[text() = 'Off-grant projects']", 3) #extra space in class

def test_submenu_authors():
    config.driver.back()
    time.sleep(1)
    click_menu('Lingvodoc creators')

def test_submenu_support():
    config.driver.back()
    time.sleep(1)
    click_menu('Support')
    #verify submenus
    waitForXpath("//a/label[text() = 'Help']", 3)
    waitForXpath("//a/label[text() = 'Support@Telegram']", 3)
    waitForXpath("//a/label[text() = 'Version']", 3)
    assert_equal(len(get_elements("//a/label[text() = 'Desktop']")), 0, "Desktop should not be found")
    

#TBD: logout, verify no Dashboard

