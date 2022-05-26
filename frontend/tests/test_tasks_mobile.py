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

def test_tasks_panel_mobile_iphone5():
    config.driver.set_window_size(320, 568) #501
    click_tasks_button()
    #clean old tasks (if needed)
    if len(get_elements("//h3[text() = 'No background tasks']")) == 0:
        waitForXpath("//button[text() = 'Clear completed']").click()
        time.sleep(1) #do not remove
    #verify tasks panel visibility
    element = waitForXpath("//h3[text() = 'No background tasks']/../../..")
    assert_in('visible', element.get_attribute("class"))
    assert_equal(len(get_elements("//div[@class='pushable']/div[contains(@class,'visible')]")), 1, "sidebar should be visible")
    waitForXpath("//button[text()='Close']")

def test_close_button():
    #close tasks sidebar by clicking on Close button
    waitForXpath("//button[text()='Close']").click()
    waitForXpath("//div[@class='pushable']")
    assert_equal(len(get_elements("//div[@class='pushable']/div[contains(@class,'visible')]")), 0, "sidebar should be invisible")
