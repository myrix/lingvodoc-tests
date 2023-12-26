#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

dictionary_01 = 'Dictionary of Kildin Saami language (village Voronino)'
dictionary_02 = 'Corpus of Udmurt texts (2021)'

def add_lexical_property_column(column_name):
    num_of_columns = len(get_elements("//div[text() = 'Fields']/../div[5]/div/div[*]"))
    time.sleep(5)  # do not delete
    waitForXpath("//button[text() = 'Add new column']").click()
    # waiting for a new column to appear
    waitForXpath("//div[@class = 'ui divided relaxed list' and count(.//button[@class = 'ui icon negative button']) = " + str(num_of_columns + 1) + "]", 20)
    # click on last field name
    # @class may be 'ui selection dropdown' or 'ui selection upward dropdown'
    get_elements("//div[starts-with(@class, 'ui selection ') and contains(@class, 'dropdown')]")[-1].click()
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = '" + column_name + "']").click()


def delete_last_lexical_property_column():
    elements = get_elements("//button[@class = 'ui icon negative button']")
    if not elements:
        return
    elt = elements[-1]
    elt.click()
    # waiting for the element to disappear
    WebDriverWait(config.driver, 20).until(EC.invisibility_of_element(elt))


def test_lexical_properties():
    # https://github.com/ispras/lingvodoc-react/issues/249
    logout()
    login(admin, password)
    dictionary = 'Dictionary of the Written Record “The Life of St. Theodore: In the Votyak Language of the Elabuga Dialect”  (1913)'
    open_lexical_properties(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
                                                                                       "div[text()='Translations']/../"
                                                                                       "div[text()='Fields']")))
    click_button_in_dialog('Close')

#https://github.com/ispras/lingvodoc-react/issues/741
def test_dictionary_properties():
    config.driver.get(server_url + "/dictionary/502/3/perspective/502/4/view")
    time.sleep(5) #do not remove
    #open dictionary properties
    waitForXpath("//div[contains(@class, 'lingvo-breadcrumbs')]//div[text() = '" + dictionary_01 + "']", 15).click()
    waitForXpath("//div[contains(@class, 'menu transition visible')]//span[text() = 'Properties']", 15).click()
    time.sleep(1)
    #verify dialog
    waitForXpath("//div[contains(@class, 'visible active lingvo-modal2')]//div[@class = 'header' and contains(text(),'" + dictionary_01 + "')]")
    click_button_in_dialog('Close')

#https://github.com/ispras/lingvodoc-react/issues/752
def test_properties_location():
    config.driver.get(server_url + "/dictionary/3648/5/perspective/3648/8/view")
    time.sleep(5) #do not remove
    #open dictionary properties
    waitForXpath("//div[contains(@class, 'lingvo-breadcrumbs')]//div[text() = '" + dictionary_02 + "']").click()
    waitForXpath("//div[contains(@class, 'menu transition visible')]//span[text() = 'Properties']", 15).click()
    time.sleep(1)
    #verify dialog
    waitForXpath("//div[contains(@class, 'visible active lingvo-modal2')]//div[@class = 'header' and contains(text(),'" + dictionary_02 + "')]")
    #verify parent language
    lang_to_verify = waitForXpath("//div[contains(text(), 'Parent language')]").text
    assert_in("Udmurt", lang_to_verify)

    #click on map to set any Location
    waitForXpath("//div[contains(@class,'leaflet leaflet-container')]").click()
    time.sleep(1) # do not remove
    location_01 = config.driver.find_element(By.XPATH, "//div[text() = 'Location']/following-sibling::div//input").get_attribute("value")
    assert_in("lat", location_01)
    assert_in("lng", location_01)
    #save location
    waitForXpath("//div[@class='disabled field']/following-sibling::button[1]").click()
    # wait for save confirmation
    waitForXpath("//div[@class='disabled field']/following-sibling::button[1][@disabled]")
    time.sleep(1)
    click_button_in_dialog('Close')
    #reopen and verify the saved location
    waitForXpath("//div[contains(@class, 'lingvo-breadcrumbs')]//div[text() = '" + dictionary_02 + "']").click()
    waitForXpath("//div[contains(@class, 'menu transition visible')]//span[text() = 'Properties']", 15).click()
    time.sleep(2) #do not remove
    #verify location is still set
    location_02 = config.driver.find_element(By.XPATH, "//div[text() = 'Location']/following-sibling::div//input").get_attribute("value")
    assert_equal(location_01, location_02)

def test_perspective_properties_has_linked_field_error():
    raise SkipTest
    # https://github.com/ispras/lingvodoc-react/issues/254
    dictionary = 'A 110-Swadesh list for the Nurlat variety of Chuvash (Anatri dialect)'
    open_initial_page()
    open_lexical_view(dictionary, table_is_empty=True)
    # it is need to do the same twice, so there is a loop
    for i in range(2):
        wait_for_successful_click("//div[text() = 'Lexical Entries']", 5, scroll=False)
        waitForXpath("//span[text() = \"'Lexical Entries' properties...\"]").click()
        waitForXpath("//div[text() = \"'Lexical Entries' properties\"]")
        add_lexical_property_column('Sound')
        add_lexical_property_column('Markup')
        # enable 'has linked field' if it is not pressed
        if not get_elements("//div[@class = 'ui checked checkbox']"):
            waitForXpath("//div[text() = 'Sound']/../..//label[text() = 'has linked field']").click()
        waitForXpath("//div[text() = 'Sound']/../../div[3]").click()
        time.sleep(5) # don't delete it because items in the drop down list take a long time to load
        # class may be 'ui active visible selection dropdown' or 'ui active visible selection upward dropdown'
        elements = get_elements("//div[starts-with(@class, 'ui active visible selection ')]//span[text() = 'Markup']")
        waitForXpath("//div[text() = 'Sound']/../../div[3]").click()
        # At the moment, the drop-down list for some reason may contain elements with the same names,
        # so we iterate over all the menu items named 'Markup'
        for element in elements:
            waitForXpath("//div[text() = 'Sound']/../../div[3]").click()
            waitForXpath("//div[starts-with(@class, 'ui active visible selection ')]")
            element.click()
            # check that no errors appear
            assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=5, assert_msg="Error message found!")
        # Restore to the original state
        delete_last_lexical_property_column()
        delete_last_lexical_property_column()
        click_button_in_dialog('Close')
