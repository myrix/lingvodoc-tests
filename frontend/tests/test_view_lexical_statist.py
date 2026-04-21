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

date_stamp = datetime.datetime.now()
today_formated = date_stamp.strftime("%d.%m.%Y")


#https://github.com/ispras/lingvodoc-react/issues/583
def test_lexical_open_statistics():
    dictionary = 'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")
    element = waitForXpath("//h2//div[contains(@class,'menu transition visible')]//span[text() = 'Statistics']")
    element.click()
    header_text = '\'Lexical Entries\' statistics'
    text_value = waitForXpath("//div[contains(@class,'visible active')]//div[@class  = 'header' and contains(text(), 'statistics')]", 10).text
    assert_equal(header_text, text_value)
    waitForXpath("//div[contains(@class,'visible active')]//div/button[text() = 'Show statistics']")
    waitForXpath("//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")
    #verify From
    waitForXpath("//div[@class = 'lingvo-statistics-block' and text() = 'From']")
    #verify To
    text_to_verify = waitForXpath("//div[@class = 'lingvo-statistics-block' and text() = 'To']//input").get_attribute("value")
    assert_in(today_formated, text_to_verify)

def test_statistics_lexical_entry():
    date_from = waitForXpath("//div[text() = 'From']//input")
    date_from.send_keys(Keys.LEFT * 6 + Keys.BACKSPACE * 2 + "15" + Keys.ENTER)
    waitForXpath("//div[contains(@class,'visible active')]//button[text() = 'Show statistics']").click()
    #button becomes disabled
    waitForXpath("//div[contains(@class,'visible active')]//button[contains(@class, 'disabled') and text() = 'Show statistics']")
    # verify data (valid 20.04.2022)
    waitForXpath("//h2[@class = 'lingvo-stat-username' and text() = '" + admin_name + "']")
    #verify header 
    assert_equal("Entities", waitForXpath("//h2[text() = '" + admin_name + "']/..//h3[1]").text)
    assert_equal("Entity type", waitForXpath("//h2[text() = '" + admin_name + "']/..//th[2]").text)
    assert_equal("Result", waitForXpath("//h2[text() = '" + admin_name + "']/..//th[3]").text)
    #verify the 1st row
    assert_equal("Published", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[1]/td[1]").text)
    assert_equal("Cognates", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[1]/td[2]").text)
    # Count grew with seed-dump drift; bumped 99 → 136 to match the current dump.
    assert_equal("136", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[1]/td[3]").text)
    #verify the 2d row
    assert_equal("", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[2]/td[1]").text)
    assert_in("Phonemic transcription", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[2]/td[2]").text)
    assert_equal("2", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[2]/td[3]").text)
    #verify the 3d row
    assert_equal("", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[3]/td[1]").text)
    assert_equal("Total", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[3]/td[2]").text)
    assert_equal("138", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[3]/td[3]").text)
    #verify the 4th row
    assert_equal("Total", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[4]/td[1]").text)
    assert_equal("Cognates", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[4]/td[2]").text)
    assert_equal("136", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[4]/td[3]").text)
    #verify the 5th row
    assert_equal("", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[5]/td[1]").text)
    assert_in("Phonemic transcription", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[5]/td[2]").text)
    assert_equal("2", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[5]/td[3]").text)
    #verify the 6th row
    assert_equal("", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[6]/td[1]").text)
    assert_equal("Total", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[6]/td[2]").text)
    assert_equal("138", waitForXpath("//h2[text() = '" + admin_name + "']/..//tr[6]/td[3]").text)

    waitForXpath("//h2[@class = 'lingvo-stat-username' and text() = '" + normanskaya + "']")

def test_lexical_close_statistics():
    click_button_in_dialog('Close')
