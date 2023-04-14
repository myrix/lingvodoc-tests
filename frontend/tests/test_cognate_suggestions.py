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


def test_lex_cognate_sugg_no_compute():
    logout()
    login(admin, password) #login as admin to see all Tools commands #387
    dictionary = 'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)
    text_to_verify1 = 'Selected dictionary group doesn'
    text_to_verify2 = 't have multiple dictionaries with selected cognate grouping field present, cognate analysis is impossible.'
    waitForXpath("//span[contains(text(),'" + text_to_verify1 +"')]", 40)
    waitForXpath("//span[contains(text(),'" + text_to_verify2 +"')]", 40)
    click_button_in_dialog('Close')
    #TBD: verify that Compute is disabled
    # -Cognate analysis, Cognate multi-language reconstruction, Cognate multi-language suggesions, Cognate reconstruction, Cognate suggestions

def test_lex_cognate_suggestions():
    #Go to initial page with languages
    open_initial_page()
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)    
    #add more verification points

def test_lex_cognate_sugg_compute_yukonda():
    click_button_in_dialog('Compute')
    #verify Analysis results (13 dictionaries, 863 cognate groups and 2439 transcriptions analysed):
    element = waitForXpath("//h3[contains(text(), 'Analysis results')]", 70)
    template_str = "//div[@class = 'lingvo-cognate-results']//div[contains(text(), '{}')]"
    waitForXpath(template_str.format('dictionaries'))
    waitForXpath(template_str.format('cognate groups'))
    waitForXpath(template_str.format('transcriptions analysed'))
    #add more verification points #171

def test_lex_cognate_sugg_connect():
    #unselect source perspective word
    source_perspective_word = 'один (первый) вариант 1ʼ (Dictionary of Yukonda dialect of Mansi - Lexical Entries)'
    waitForXpath("//label[contains(text(), '" + source_perspective_word + "')]").click()
    time.sleep(1) #do not remove
    element = waitForXpath("//div[@class='lingvo-cognate-result-segment' and position()=2]//button[text() = 'Connect']")
    scroll_to(element)
    element.click()
    time.sleep(1) #do not remove
    element = waitForXpath("//div[@class = 'lingvo-cognate-count']/span[1]", 10)
    assert_in('left', element.text)
    element = waitForXpath("//div[@class = 'lingvo-cognate-count']/span[2]", 10)
    assert_in('connect', element.text) #connecting, then connected
    #TBD: add more points for verification

#https://github.com/ispras/lingvodoc-react/issues/544
def test_selection_lags():
    segment = "//div[@class='lingvo-cognate-result-segment'][2]"
    waitForXpath(segment + "//button[text() = 'Connect' and not(contains(@class, 'disabled'))]")
    ch_bxs = get_elements(segment + "//div[contains(@class, 'checked checkbox')]")

    for ch in ch_bxs[:-1]:
        ch.click()
    # checking for lags
    waitForXpath(segment + "//button[text() = 'Connect' and contains(@class, 'disabled')]", 0, before=0)

    ch_bxs[0].click()
    # checking for lags
    waitForXpath(segment + "//button[text() = 'Connect' and not(contains(@class, 'disabled'))]", 0, before=0)


def test_lex_cognate_sugg_connect_closedialog():    
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()  

def test_compute_nizyam_pagination():
    open_initial_page()
    dictionary = 'Dictionary of Nizyam dialect of the Khanty language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)    
    click_button_in_dialog('Compute')
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 220)
    #verify pagination
    pagination_xpath = "//div[@class='lingvo-cognate-result-block']//div[contains(@class, 'ui pagination lingvo-pagination menu')]"
    waitForXpath(pagination_xpath)
    attribute_value = waitForXpath(pagination_xpath + "/a[1]").get_attribute("aria-label")
    assert_in("First item", attribute_value)
    attribute_value = waitForXpath(pagination_xpath + "/a[3][@class = 'active item']").get_attribute("value")
    assert_in("1", attribute_value)
    #verify perspective word on the first page
    source_perspective_word = 'радоваться|радостьʼ (Dictionary of Nizyam dialect of the Khanty language - Lexical Entries)'
    waitForXpath("//label[contains(text(), '" + source_perspective_word + "')]")
    assert_equal(len(get_elements("//label[contains(text(), '" + source_perspective_word + "')]")), 1, "perspective word should be found")
    #click 4 page
    waitForXpath(pagination_xpath + "/a[6]").click()
    attribute_value = waitForXpath(pagination_xpath + "/a[6][@class = 'active item']").get_attribute("value")
    assert_in("4", attribute_value)
    assert_equal(len(get_elements("//label[contains(text(), '" + source_perspective_word + "')]")), 0, "perspective word should not be found")
    assert_equal(len(get_elements(pagination_xpath)), 2, "There should be 2 pagination menus")
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()

def test_cognate_sugg_unauth_user():
    logout()
    config.driver.get(server_url + "/dictionary/1559/19/perspective/1559/20/view")
    time.sleep(5) #do not remove
    waiting_for_table_to_appear()
    #verify that there is no Cognate suggestions in Tools menu for unauth user #387
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    assert_equal(len(get_elements("//div[contains(text(), '"+ Cognate_suggestions +"')]")), 0, "Cognate suggestions command should not be available")


#TBD: add more tests
#Find a dictionary and verify text: 'Perspective does not have any grouping fields, cognate analysis is impossible.'
#only 2 checkboxes available, deselect one word Verify that Connect is disabled. 


