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

def test_open_tools_maps():
    submenu('Tools', 'Map of the languages and dialects')
    time.sleep(1) #do not remove
    #verify zoom in 
    waitForXpath("//a[@title = 'Zoom in' and text() = '+']", 3)
    #verify marker
    waitForXpath("//div[contains(@class, 'leaflet-marker-icon marker-cluster')]//div//span[text() = '4']", 10)

#https://github.com/ispras/lingvodoc-react/issues/175
def test_map_parts_loaded():
    import requests
    headers = {'User-Agent': 'BigMap/2.0'}
    images = get_elements("//div[contains(@class, 'leaflet-tile-container')]/img")
    assert images, "No any image is on the map"
    for img in images:
        src = img.get_attribute('src')
        resp = requests.get(src, headers=headers).status_code
        #print(src, resp)
        assert resp == 200, "Some places on the map are gray"

#https://github.com/ispras/lingvodoc-react/issues/321
def test_map_height():
    map_height = waitForXpath("//div[contains(@class, 'leaflet-container')]").rect['height']
    win_height = waitForXpath("//div[contains(@class, 'page-content')]").rect['height']
    assert map_height > win_height * 0.85, "The map is not expanded to the bottom"

#TBD: add more scenario 
# hover over the marker
# click the dictionary 


