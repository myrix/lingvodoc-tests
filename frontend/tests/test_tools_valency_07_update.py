#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

date_stamp = str(datetime.datetime.now())[-4:]
corpus_name_01 = "Test_corpus_translation" + date_stamp
corpus_perspective_name_01 = "Test_corpus perspective" + date_stamp
perspective_02 = 'Altaic languages › Turkic languages › Yakut › The corpus is glossed "Tolko" ("Fate") in the Yakut language › The corpus is glossed "Tolko" ("Fate") in the Yakut language'

#https://github.com/ispras/lingvodoc-react/issues/767
def test_update_valency():
    open_tools_valency()
    create_valency_data(perspective_02)
    #click Update valency button if it is avaiable
    if len(get_elements("//*[contains(text(), 'Update valency data')]")) > 0:
        waitForXpath("//*[contains(text(), 'Update valency data')]").click()
        time.sleep(1) #do not remove
        waitForXpathDisappear("//*[contains(text(), 'Update valency data...')]", 15)
        #verify message
        waitForXpath("//div[contains(@class,'ui green') and text()='Updated valency data.']", 60)
    
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_in('Instances (1-25', text_to_verify)

#https://github.com/ispras/lingvodoc-react/issues/663
def test_create_valency_data():
    open_initial_page()
    dashboard_create_corpus_open()
    select_parent_language('Uralic')
    dictionary_name_and_metadata(corpus_name_01)
    corpus_perspective_add(corpus_perspective_name_01)
    url = waitForXpath("//div[text() = 'Your corpus is created, click ']/a[text() = 'here']").get_attribute('href')
    upload_and_apply_parser(
        corpus_url=url,
        parser_file="Данилов Г. Гурт пумын.odt",
        parser_name="Парсер коми-зырянского языка Т.Архангельского",
    )
    open_initial_page()
    open_tools_valency()
    if create_valency_data(f"Uralic › {corpus_name_01} › {corpus_perspective_name_01}"):
        waitForXpath("//div[contains(@class,'ui green') and text()='Created valency data.']", 30, before=1)
    else:
        print("[WARNING] 'Create valency data' button is not available")
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=5)
