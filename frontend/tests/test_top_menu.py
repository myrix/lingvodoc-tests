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

def test_signed_top_menu():
    waitForXpath("//span[text() = 'Lingvodoc 3.0']", 15)
    #verify dashboard is not in top menu
    assert_equal(len(get_elements("//div[contains(@class, 'top_menu')]/span[text() = 'Dashboard']")), 0, "menu Dashboard should not be found")

#logout
def test_top_menu():
    logout()
    waitForXpath("//span[text() = 'Lingvodoc 3.0']", 15)
    waitForXpath("//div[text() = 'Sign In']")
    waitForXpath("//div[text() = 'Sign Up']")
    waitForXpath("//img[@class = 'icon-tasks']")
    waitForXpath("//div[text() = ' Eng']")
    #TBD: add more verification points and position, verify that we do not have Dashboard

#TBD: add more tests for
# user_submenu
# tasks_submenu
# languages_submenu