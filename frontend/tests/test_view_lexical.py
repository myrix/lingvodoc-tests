#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_open_lexical():
    open_lang_db_dictionaries()
    #verify list of dictionaries
    dict_to_verify = 'Dictionary of Forest dialect of Enets language (1970)'
    waitForXpath("//li/span[contains(text(),'" + dict_to_verify + "')]", 20)
    waitForXpath("//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']")
    #click view ->Lexical Entries
    waitForXpath("//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']").click()
    waitForXpath("//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Lexical Entries']")
    waitForXpath("//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Paradigms']")

    waitForXpath("//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Lexical Entries']").click()
    #TBD: add verification points
    waitForXpath("//div/div[text() = 'Lexical Entries']")
    time.sleep(2) #do not remove
    element = waitForXpath("//div/a[@class = 'active item' and contains(text(),'View published') and position() = 3]")
    assert_equal('View published (74)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'View contributions') and position() = 4]")
    assert_equal('View contributions (5)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'Merge suggestions') and position() = 5]")
    assert_equal('Merge suggestions', element.text)

def test_lexical_header():
    waiting_for_table_to_appear()
    waitForXpath("//th/ul/li/label[contains(text(),'Phonemic  transcription')]")
    #TBD: add more verification points

def test_lexical_body():
    text_to_verify = 'piiʔɛza, piis- AOR.3SG.SOsg piiʔɛ-za'
    waitForXpath("//tbody/tr[8]/td[1]/ul/li[text() = '" + text_to_verify + "']")
    text_to_verify = 'maxa [maxa]'
    waitForXpath("//tbody/tr[3]/td[2]/ul/li[text() = '" + text_to_verify + "']")
    text_to_verify = 'бояться (он его боится)'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']")
    #TBD: add more verification points

def test_order_meaning():
    #390
    #initial sorted by meaning column asc
    text_to_verify = 'бояться (он его боится)'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']", 10)
    #click on the header column -desc
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..").click()
    text_to_verify = 'шест на чуму бывает (0,43)'
    waitForXpath("//tbody/tr[1]/td[3]/ul/li[text() = '" + text_to_verify + "']")
    text_to_verify = 'чумовище (0,20 двойной)'
    waitForXpath("//tbody/tr[2]/td[3]/ul/li[text() = '" + text_to_verify + "']")
    #click on the header column - no sorting
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..").click()
    text_to_verify = 'мы двое'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']", 10)
    #click on the column header - asc
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..").click()
    text_to_verify = 'бояться (он его боится)'
    waitForXpath("//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']", 10)
    text_to_verify = 'бояться (я боюсь)'
    waitForXpath("//tbody/tr[9]/td[3]/ul/li[text() = '" + text_to_verify + "']")

def test_cognates_add_connection_default_search_01():
    # https://github.com/ispras/lingvodoc-react/issues/248
    open_initial_page()
    dictionary = 'Dictionary of the Written Record “God’s Law: Picture Book for Young Children. In the Votyak Language of the Glazov Dialect”, (1912)'
    open_lexical_view(dictionary)
    waitForXpath("//div[contains(@class,'ui tabular menu')]/a[contains(text(),'Edit')]", 15).click()
    #reorder decs to see январь
    waitForXpath("//th//li/label[contains(text(),'Meaning')]/../../..", 10).click()
    waitForXpath("//td//div[text()='январь']", 5) #wait for word to be appear on the top
    waitForXpath("//button[text()=\"Cognates\"]", 15).click()
    waitForXpath("//div[text()='Grouping tag']", 15)
    waitForXpath("//a[text()='Add connection']", 15).click()
    
    waitForXpath("//i[contains(@class,'search icon')]", 60).click()
    check_text_of_element(xpath="//a[starts-with(text(),'Paradigms')]",
                          timeout=15,
                          regex='Paradigms: ((\d)+ result\(s\))?$',
                          assert_msg='Can not find string like "Paradigms: 5 result(s)"')

def test_cognates_add_conn_default_search_01_close():
    # close window
    waitForXpath("//i[contains(@class,'close icon')]", 15).click()

#logout
def test_unauth_open_lexical():
    logout()
    dictionary = 'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)

def test_unauth_lexical_header():
    waitForXpath("//th/ul/li/label[contains(text(),'Word')]", 15)
    waitForXpath("//th/ul/li/label[contains(text(),'Phonemic  transcription')]")
    #TBD: add more verification points
    #create def test_unauth_lexical_body()
    #verify that data is the same.

def test_unauth_open_tabs():
    #verify that edit, published menus are not available if user is not logged in
    element = waitForXpath("//div/a[@class = 'active item' and contains(text(),'View published') and position() = 1]", 15)
    assert_equal('View published (74)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'View contributions') and position() = 2]")
    assert_equal('View contributions (5)', element.text)
    element = waitForXpath("//div/a[@class = 'item' and contains(text(),'Merge suggestions') and position() = 3]")
    assert_equal('Merge suggestions', element.text)

def test_unauth_lexical_entries_cmds():
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]").click()
    time.sleep(1)
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]")
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")
    waitForXpath("//h2//div[contains(@class,'menu transition visible')]/a/span[contains(text(),'Paradigms')]")
    waitForXpath("//h2//div[contains(@class,'menu transition visible')]/div[2]/span[contains(text(),'statistics...')]")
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
    waitForXpath("//div[contains(@class,'ui tabular menu')]/a[contains(text(),'Edit')]", 15).click()
    waitForXpath("//button[text()='Cognates']", 15).click()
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
    wait_for_successful_click("//div[contains(@class,'ui tabular menu')]/a[contains(text(), 'Edit')]", 15)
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
    waitForXpath("//i[contains(@class, 'search icon')]", 15).click()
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
    config.driver.find_element_by_xpath("//a[starts-with(., 'Edit (')]").click()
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
    config.driver.find_element_by_xpath("//button[text()='Cancel']").click()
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
    waitForXpath("//div[contains(@class,'ui tabular menu')]/a[contains(text(),'Edit')]", 15).click()
    waitForXpath("//button[text()='Cognates']", 15).click()
    waitForXpath("//a[text()='Add connection']", 15).click()
    element = waitForXpath("//input[@placeholder = 'Type to search']", 15)
    element.send_keys(Keys.CONTROL + 'a')
    element.send_keys("per")
    waitForXpath("//input[@placeholder = 'Type to search']/../button[*]", 15).click()
    waitForXpath("//div[contains(@class, 'rst__tree')]", timeout)
    waitForXpath("//button[text()='Cancel']", 15).click()

def test_hidden_perspective_access():
    #https://github.com/ispras/lingvodoc-react/issues/389
    config.driver.get("http://83.149.198.62/dictionary/1574/274855/perspective/1574/274858/view")
    time.sleep(5) #do not remove
    #verify that admin has access to the perspective
    waitForXpath("//div[contains(text(),'Tools')]")
    waitForXpath("//a[contains(text(),'View published')]")

def test_hidden_perspective_no_access():
    #https://github.com/ispras/lingvodoc-react/issues/389
    logout()
    login(username, password)
    config.driver.get("http://83.149.198.62/dictionary/1574/274855/perspective/1574/274858/view")
    time.sleep(5) #do not remove
    #verify that julianor does not have access to the perspective 
    text_to_verify_01 = 'Perspective is hidden and you'
    text_to_verify_02 = 't have permissions to access it.'
    waitForXpath("//div[contains(text(),'" + text_to_verify_01 + "')]")
    waitForXpath("//div[contains(text(),'" + text_to_verify_02 + "')]", 2)
#login and verify Edit, Publish menus
#TBD: add more tests
#order
#filter
#pages
#Lexical Entries -> commands ('Lexical Entries' roles... etc)
#Tests for Edit etc tabs
#Add lexical entry
#Remove Lexical entry
#Merge Lexical entries
