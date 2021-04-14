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
    click_menu('Tools')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Maps']/../a").click()
    time.sleep(1) #do not remove
    #verify zoom in 
    waitForXpath("//a[@title = 'Zoom in' and text() = '+']", 3)
    #verify marker
    waitForXpath("//div[@class = 'leaflet-marker-icon marker-cluster marker-cluster-small leaflet-zoom-animated leaflet-interactive']")

#TBD: add more scenario 
# hover over the marker
# click the dictionary 


