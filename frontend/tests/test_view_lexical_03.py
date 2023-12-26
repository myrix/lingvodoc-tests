#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

#logout
def test_unauth_open_lexical():
    logout()
    dictionary = 'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)

def test_unauth_lexical_header():
    waiting_for_table_to_appear()
    waitForXpath("//th//li/label[contains(text(),'Phonemic  transcription')]")
    #TBD: add more verification points
    #create def test_unauth_lexical_body()
    #verify that data is the same.

def test_unauth_open_tabs():
    #verify that edit, published menus are not available if user is not logged in
    element = waitForXpath("//div/a[@class = 'active item' and contains(text(),'View published') and position() = 1]", 15)
    assert_equal('View published (74)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'View contributions') and position() = 2]")
    assert_in('View contributions (', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'Merge suggestions') and position() = 3]")
    assert_equal('Merge suggestions', element.text)

def test_unauth_lexical_entries_cmds():
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]").click()
    time.sleep(1)
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]")
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")
    waitForXpath("//h2//div[contains(@class,'menu transition visible')]/a/span[contains(text(),'Paradigms')]")
    waitForXpath("//h2//div[contains(@class,'menu transition visible')]//span[contains(text(),'Statistics')]")
    #TBD: add more verification points


# logged in as administrator
def test_cognates_button():
    # https://github.com/ispras/lingvodoc-react/issues/246
    xpath = "//a[starts-with(text(),'Lexical Entries')]"
    timeout = 15
    regex = "Lexical Entries: (\d)+ result\(s\)$"
    assert_msg = 'Can not find string like "Lexical Entries: 3 result(s)"'

    login(admin, password)
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    waitForXpath("//div[contains(@class,'ui tabular')]/a[contains(text(),'Edit')]", 15).click()
    waitForXpath("//button[text()='Cognates']", 30).click()
    check_text_of_element(xpath=xpath,
                          timeout=timeout,
                          regex=regex,
                          assert_msg=assert_msg)

    waitForXpath("//button[text()='Cancel']", 15).click()
    waitForXpath("//button[text()='Cognates']", 15).click()
    check_text_of_element(xpath=xpath,
                          timeout=timeout,
                          regex=regex,
                          assert_msg=assert_msg)

    waitForXpath(xpath, timeout).click()
    wait_for_successful_click("//body[*]/div[3]/div[*]/div[*]/button[text() = 'Cancel']", 15)
    check_text_of_element(xpath=xpath,
                          timeout=timeout,
                          regex=regex,
                          assert_msg=assert_msg)
    # close window
    waitForXpath("//i[contains(@class,'close icon')]", 15).click()


def test_search_and_cognates_button():
    #https://github.com/ispras/lingvodoc-react/issues/247
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    wait_for_successful_click("//div[contains(@class,'ui tabular')]/a[contains(text(), 'Edit')]", 15)
    waitForXpath("//button[text() = 'Cognates']", 15)
    element = waitForXpath("//input[contains(@class, 'white')]", 15)
    input_text = "perV"
    element.send_keys(input_text)
    waitForXpath("//button[contains(@type, 'submit')]", 50).click()
    time.sleep(1) #do not remove
    waitForXpath("//button[text() = 'Cognates']", 15).click()
    waitForXpath("//a[text() = 'Add connection']", 15).click()
    element = waitForXpath("//input[@placeholder = 'Type to search']", 15)
    element.clear()
    element.send_keys(input_text)
    waitForXpath("//i[contains(@class, 'lingvo-icon_search2')]", 15).click()
    time.sleep(2)
    waitForClickableXpath("//a[starts-with(text(), 'starling_source')]", 15).click()
    waitForXpath("//tbody[*]/tr[1]/td[*]/button[text() = 'Connect']", 15).click()
    waitForXpath("//div[text() = 'Connected']", 15)
    waitForXpathDisappear("//div[text() = 'Connected']", 15)
    waitForXpath("//table[contains(@class, 'ui celled padded table')]", 15)

    # return to the original state
    waitForXpath( "//body[*]/div[3]/div[*]/div[*]/button[text() = 'Cancel']", 15).click()
    waitForXpath( "//a[text() = 'View']", 15).click()
    waitForXpath("//button[text() = 'Disconnect']", 15).click()
    waitForXpath("//div[text() = 'Disconnected']", 15)
    waitForXpathDisappear("//div[text() = 'Disconnected']", 15)
    waitForXpath("//button[text() = 'Cancel']", 15).click()
    # clear search
    element = waitForXpath("//input[contains(@class, 'white')]", 15)
    element.clear()
    element.send_keys(Keys.ENTER)


def test_cognates_add_connection_default_search_02():
    # https://github.com/ispras/lingvodoc-react/issues/250
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    config.driver.find_element(By.XPATH, "//a[starts-with(., 'Edit (')]").click()
    waitForXpath("//button[text()='Cognates']", 15)
    element = waitForXpath("//input[contains(@class,'white')]", 15)
    element.clear()
    element.send_keys("perV")
    waitForXpath("//button[contains(@type,'submit')]", 50).click()
    waitForXpath("//button[text()='Cognates']", 15).click()
    waitForXpath("//a[text()='Add connection']", 15).click()
    element = waitForXpath("//input[@placeholder='Type to search']", 15)
    assert_equal(element.get_attribute('value'), "*perV")

    # close window
    config.driver.find_element(By.XPATH, "//button[text()='Cancel']").click()
    # clear search
    element = waitForXpath("//input[contains(@class,'white')]", 15)
    element.clear()
    element.send_keys(Keys.ENTER)


def test_cognates_add_connection_search_performance():
    # https://github.com/ispras/lingvodoc-react/issues/245
    timeout = 10
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    waitForXpath("//div[contains(@class,'ui tabular')]/a[contains(text(),'Edit')]", 15).click()
    waitForXpath("//button[text()='Cognates']", 15).click()
    waitForXpath("//a[text()='Add connection']", 15).click()
    element = waitForXpath("//input[@placeholder = 'Type to search']", 15)
    element.send_keys(Keys.CONTROL + 'a')
    element.send_keys("per")
    waitForXpath("//input[@placeholder = 'Type to search']/../button[*]", 15).click()
    waitForXpath("//div[contains(@class, 'rst__tree')]", timeout)
    ### 434
    waitForXpath("(//a[contains(text(), 'result(s)')])[1]").click()
    waitForXpath("(//button[text() = 'Connect'])[1]", before=1).click()
    waitForXpath("(//button[text() = 'Cancel'])[2]", before=1).click()
    waitForXpath("//a[@class = 'item' and text() = 'View']", before=1).click()
    waitForXpath("//a[starts-with(text(), 'starling_source:')]").click()
    waitForXpath("//tbody//span[contains(text(), 'per')]")
    waitForXpath("(//button[text()='Cancel'])[2]").click()
    ###
    waitForXpath("//button[text()='Cancel']").click()

def test_hidden_perspective_access():
    #https://github.com/ispras/lingvodoc-react/issues/389
    config.driver.get(server_url + "/dictionary/1574/274855/perspective/1574/274858/view")
    time.sleep(5) #do not remove
    #verify that admin has access to the perspective
    waitForXpath("//div[contains(text(),'Tools')]")
    waitForXpath("//a[contains(text(),'View published')]")

#https://github.com/ispras/lingvodoc-react/issues/733
def test_perspective_info_loading():
    open_initial_page()
    cdriver().get(server_url + '/dictionary/4830/23/perspective/4830/27/edit')
    # Minimal time
    waitForXpath("//button[text() = 'Add lexical entry']", 0, before=0)

def test_hidden_perspective_no_access():
    #https://github.com/ispras/lingvodoc-react/issues/389
    logout()
    login(username, password)
    config.driver.get(server_url + "/dictionary/1574/274855/perspective/1574/274858/view")
    time.sleep(5) #do not remove
    #verify that julianor does not have access to the perspective 
    text_to_verify_01 = 'Perspective is hidden and you'
    text_to_verify_02 = 't have permissions to access it.'
    waitForXpath("//div[contains(text(),'" + text_to_verify_01 + "')]")
    waitForXpath("//div[contains(text(),'" + text_to_verify_02 + "')]", 2)
