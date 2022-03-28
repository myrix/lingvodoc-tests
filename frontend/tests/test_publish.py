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


def test_publish_entry():
    # https://github.com/ispras/lingvodoc-react/issues/142
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/2866/5/perspective/2866/9/publish")
    time.sleep(5)
    # wait button appear
    waitForXpath("//button[contains(@class,'positive button') and text() = 'Publish Entities']", 10)
    #verify Publish(1)
    assert_equal(len(get_elements("//a[@class = 'active item' and contains(@href, '/2866/9/publish')]")), 1, "we should have only 1 entry in the table")
    text_to_verify = waitForXpath("//a[contains(text(),'Publish')]").text
    safe_assert_equal(text_to_verify, 'Publish (1)')
    #verify View Published(0)
    text_to_verify = waitForXpath("//a[contains(text(),'View published')]").text
    safe_assert_equal(text_to_verify, 'View published (0)')

    #activate checkbox
    #waitForXpath("//table//input[@type='checkbox']/following-sibling::label[1]").click()
    waitForXpath("//a[contains(@href, 'test Катехизис 13.12.eaf')]/../following-sibling::div").click()
    time.sleep(1)
    #verify button becomes disabled
    waitForXpath("//button[contains(@class,'positive disabled button') and text() = 'Publish Entities']")
    text_to_verify = waitForXpath("//a[contains(text(),'Publish')]").text
    safe_assert_equal(text_to_verify, 'Publish (1)')
    #verify View Published(1)
    text_to_verify = waitForXpath("//a[contains(text(),'View published')]").text
    safe_assert_equal(text_to_verify, 'View published (1)')

def test_unpublish_entry():
    #deactivate checkbox
    waitForXpath("//a[contains(@href, 'test Катехизис 13.12.eaf')]/../following-sibling::div").click()
    time.sleep(1)
    #verify button becomes enabled
    waitForXpath("//button[contains(@class,'positive button') and text() = 'Publish Entities']")
    text_to_verify = waitForXpath("//a[contains(text(),'Publish')]").text
    safe_assert_equal(text_to_verify, 'Publish (1)')
    #verify View Published(0)
    text_to_verify = waitForXpath("//a[contains(text(),'View published')]").text
    safe_assert_equal(text_to_verify, 'View published (0)')
