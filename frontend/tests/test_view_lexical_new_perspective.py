#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config # pylint: disable=unused-import
from config import *

dictionary_name_01 = 'Dictionary of Kalmyk language'
date_stamp = str(datetime.datetime.now())[-4:]
perspective_name_01 = 'Test_new_perspective' + date_stamp


#https://github.com/ispras/lingvodoc-react/issues/782
def test_create_new_perspective():
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/4995/1/perspective/4995/2/edit")
    time.sleep(5)
    waitForXpath("//button[contains(text(), 'Add lexical entry')]", 15)
    waitForXpath("//h2//div[text() = '" + dictionary_name_01 + "']", 15).click()
    waitForXpath("//h2//div[contains(text(),'" + dictionary_name_01 + "')]/..//div[contains(@class,'menu transition visible')]")
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]//span[contains(text(),'perspective...')]")
    element.click()
    #verify dialog Create perspective appears
    waitForXpath("//div[contains(@class,'visible active')]//div[text() = 'Create perspective']", 10)
    #add perspective name
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter perspective translation field
    set_text("//div[contains(@class, 'ui action input')]/input", perspective_name_01)
    time.sleep(1)
    waitForXpathDisappear("//div[@class='actions']//button[contains(@class, 'disabled') and text() = 'Save']")
    click_button_in_dialog('Save')

    #verify that a new perspective was created
    waitForXpath("//h2//div[contains(text(),'starling_source')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'starling_source')]/..//div[contains(@class,'menu transition visible')]")
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]//span[text()='" + perspective_name_01 + "']")
    element.click()
    #verfiy perspective is opened
    waitForXpath("//h2//div[text() = '" + perspective_name_01 + "']", 15)
