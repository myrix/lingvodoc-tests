#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time # pylint: disable=unused-import
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_lex_cognate_analysis_for_perspective_authors():
    dictionary = 'Dictionary of Izhma dialect of Komi-Zyrian language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    #open Tools menu
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    assert_equal(len(get_elements("//div[contains(text(), '"+ Cognate_analysis +"')]")), 1)


def test_no_compute_for_nonauthor():
    open_initial_page()
    logout()
    dictionary = 'Dictionary of Izhma dialect of Komi-Zyrian language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    #open Tools menu
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    #Verify that for nonauthors Cognate commands are not accessible #445
    assert_equal(len(get_elements("//div[contains(text(), '"+ Cognate_analysis +"')]")), 0, "Cognate command should not be found")

def test_select_all_dictionaries_option():
    open_initial_page()
    login(admin, password)
    dictionary = 'Dictionary of Komi-Zyrian language of P.S.Pallas, XVIII cent. form A. J. Sjögren'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_analysis)
    #verify that Compute button is available #547
    waitForXpath("//button[@class = 'ui button lingvo-button-violet' and text() = 'Compute']", 25)
    #Make Select/deselect all dictionaries - OFF
    waitForXpath("//label[text() = 'Select/deselect all dictionaries']/../../div[contains(@class, 'checkbox')]").click()
    #verify that Compute button becomes disabled
    waitForXpath("//button[contains(@class, 'disabled') and text() = 'Compute']")
    #Make Select/deselect all dictionaries - ON
    waitForXpath("//label[text() = 'Select/deselect all dictionaries']/../../div[contains(@class, 'checkbox')]").click()
    #verify that Compute button becomes enabled
    waitForXpath("//button[@class = 'ui button lingvo-button-violet' and text() = 'Compute']")

#https://github.com/ispras/lingvodoc-react/issues/239
def test_elements_overlapping_1():
    dict_path = '/dictionary/2059/5674/perspective/2059/5675/view'
    config.driver.get(server_url + dict_path)
    waiting_for_table_to_appear()
    open_tools(Cognate_analysis)
    waitForXpath("//button[contains(@class, 'lingvo-button-violet') and text() = 'Compute']", 25).click()
    waitForXpath("//h3[text() = 'Analysis results']", 120)
    plot1 = waitForXpath("//*[local-name()='g' and @class='xy']")
    plot2 = waitForXpath("//div[@id='scene']")
    legend1 = waitForXpath("(//*[local-name()='g' and @class='legend'])[1]")
    legend2 = waitForXpath("(//*[local-name()='g' and @class='legend'])[2]")
    assert plot1.location['y'] + plot1.size['height'] <= legend1.location['y'], "The legend overlaps the 2d plot"
    assert plot2.location['y'] + plot2.size['height'] <= legend2.location['y'], "The legend overlaps the 3d plot"

#https://github.com/ispras/lingvodoc-react/issues/444
def test_elements_overlapping_2():
    dict_path = '/dictionary/3688/1/perspective/3688/2/view'
    config.driver.get(server_url + dict_path)
    waitForXpath("//div[starts-with(text(), 'Total items:')]", 15)
    open_tools(Cognate_analysis)
    waitForXpath("//button[contains(@class, 'lingvo-button-violet') and text() = 'Compute']", 25).click()
    waitForXpath("//h3[text() = 'Analysis results']", 1200)
    plot1, legend1, plot2, legend2 = tuple(get_elements("//div[@class='js-plotly-plot']"))
    assert plot1.location['y'] + plot1.size['height'] <= legend1.location['y'], "The legend overlaps the 2d plot"
    assert plot2.location['y'] + plot2.size['height'] <= legend2.location['y'], "The legend overlaps the 3d plot"
