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


def merge_first_unmerged_group():
    # searches for the first group that has a 'Merge group' button
    # and merges all the elements in it

    MAX_GROUPS_ON_PAGE = 10
    button_found = False

    # search first available group with "Merge group" button
    for i in range(2, MAX_GROUPS_ON_PAGE + 2):
        try:
            config.driver.find_element(By.xpath("//div[@class='lingvo-segment']/div[" + str(i) +"]/div[3]/div/button[text()='Merge group']"))
        except Exception as exc:
            pass
        else:
            button_found = True
            break
    if not button_found:
        assert False, "Cannot find group to merge"
    # when you click on the checkbox for an entire group,
    # for some reason all the elements from this group are not always selected,
    # sometimes more elements are added to this group and you need to click on this checkbox several times
    MAX_CLICKS_ON_CHECKBOX = 100
    # MAX_CLICKS_ON_CHECKBOX is the maximum number of clicks to select all items from this group
    xpath = "//div[@class='lingvo-segment']/div[" + str(i) +"]//thead/tr/th[1]/div"
    elt = waitForXpath(xpath, 15)
    # click on the checkbox until all items are selected
    for click_num in range(MAX_CLICKS_ON_CHECKBOX):
        wait_for_successful_click(xpath, 10)
        if elt.get_attribute('class') == 'ui checked fitted checkbox lingvo-checkbox':
            break
    if elt.get_attribute('class') != 'ui checked fitted checkbox lingvo-checkbox':
        assert False, "Cannot select all checkboxes in merge group"
    wait_for_successful_click("//div[@class='lingvo-segment']/div[" + str(i) +"]//button[text()='Merge group']", 10)


def test_merge_on_several_pages():
    # https://github.com/ispras/lingvodoc-react/issues/229

    # This test changes the state of the database. After about 10 launches it stops passing
    logout()
    login(admin, password)
    dictionary = 'Dictionary of the Written Record “The Life of St. Theodore: In the Votyak Language of the Elabuga Dialect”  (1913)'
    open_lexical_view(dictionary)
    waitForXpath("//a[text()='Merge suggestions']", 15).click()
    waitForXpath("//label[contains(text(), 'With field selection')]", 15).click()
    waitForXpath("//button[text()= 'Add field']", 15).click()
    waitForXpath("//div[contains(text(), 'Levenshtein')]/../../../div[1]/div[*]", 15).click()
    waitForXpath("//span[text() = 'Word']", 15).click()
    elt = waitForXpath("//div[contains(@class, 'ui labeled input')]/input", 15)
    elt.clear()
    elt.send_keys("1.0")
    time.sleep(1) # do not remove
    waitForXpathDisappear("//button[contains(@class, 'disabled')]/span[contains(text(), 'Loading perspective data')]", 20) #766
    waitForXpath("//button[text() = 'View suggestions']", 15).click()
    waitForXpath("//div[starts-with(text(), 'Group #0, confidence: ')]", 15)
    merge_first_unmerged_group()
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=10)
    merge_first_unmerged_group()
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=10)
    xpath = "//a[text() = '2']"
    elt = waitForXpath(xpath, 15)
    action = ActionChains(config.driver)
    action.move_to_element(elt)
    wait_for_successful_click(xpath, 10, scroll=False)
    # check that we have successfully switched to the second page
    waitForXpath("//div[starts-with(text(), 'Group #10')]", 15)
    merge_first_unmerged_group()
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=10)
    merge_first_unmerged_group()
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=10)

#https://github.com/ispras/lingvodoc-react/issues/811
def test_unauthorized_view():
    logout()
    cdriver().get(server_url + '/dictionary/4977/1/perspective/4977/2/merge')
    waitForXpath("//button[text() = 'View suggestions']").click()
    waitForXpath("//div[text() = 'Group #0, confidence: 1']", 20)
