import os
import datetime
import traceback
import re                       # pylint: disable=unused-import
import uuid                     # pylint: disable=unused-import
import time                     # pylint: disable=unused-import
from selenium import webdriver  # pylint: disable=unused-import
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.firefox.options import Options as FirefoxOptions  # pylint: disable=unused-import
from selenium.webdriver.chrome.options import Options as ChromeOptions 
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains # pylint: disable=unused-import
from selenium.webdriver.common.keys import Keys  # pylint: disable=unused-import
from nose.tools import *
from nose import SkipTest # pylint: disable=unused-import

import config

jenkins_job   = os.getenv("JOB_URL", "")

def cdriver():
    return config.driver

def refresh():
    cdriver().refresh()
    time.sleep(2)

def refreshForXpathAppear(xpath, times=3):
    for count in range(times):
        if get_element(xpath):
            break
        refresh()
    return get_element(xpath)

def get_current_url():
    return cdriver().current_url

def create_screenshot(levFunction=2):
    function_name =  traceback.extract_stack(None, levFunction)[0][2]
    date_stamp = str(datetime.datetime.now())
    date_stamp = date_stamp.replace(" ", "_").replace(":", "_").replace("-", "_")
    screenshot_name_to_save = "./Screenshots/" + date_stamp + "_" + function_name + '_' + config.browser + ".png"
    print("Screenshot is taken: " + screenshot_name_to_save)
    cdriver().save_screenshot(screenshot_name_to_save)
    if jenkins_job :
        print("Screenshot URL: " + jenkins_job + "ws/frontend/" +screenshot_name_to_save) # in Jenkins execution it will print URL also
    else:
        print ("Failed on URL", get_current_url())

def get_elements(xpath):
    return cdriver().find_elements(By.XPATH, xpath)

def get_element(xpath):
    try:
        elements = get_elements(xpath)
        if elements:
            return elements[0]
        return None
    except TimeoutException:
        create_screenshot(3)
        safe_print("Failed to find xpath: `" + safe_str(xpath) + "`")
        raise
    return None

def try_(test_function, *args):
    try:
        return test_function(*args)
    except Exception as err:
        create_screenshot(3)
        safe_print(err)
        raise

def waitForXpathDisappear(xpath, timeout=5,) :
    try:
        return WebDriverWait(cdriver(), timeout).until_not(EC.visibility_of_element_located((By.XPATH, xpath)))
    except TimeoutException:
        create_screenshot(3)
        safe_print("Failed to wait dissapearing xpath: `" + safe_str(xpath) + "`")
        raise

def waitForXpath(xpath, timeout=5, before=0.3):
    try:
        time.sleep(before)
        return WebDriverWait(cdriver(), timeout).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    except TimeoutException:
        create_screenshot(3)
        safe_print("Failed to find xpath: `" + safe_str(xpath) + "`")
        raise

def click(element):
    element.click()

def scroll_to(element):
    cdriver().execute_script('return arguments[0].scrollIntoView({block: "center"});', element)

def waitForUnclickableXpath(xpath, timeout=5,) :
    return WebDriverWait(cdriver(), timeout).until_not(EC.element_to_be_clickable((By.XPATH, xpath)))

def waitForClickableXpath(xpath, timeout=5) :
    return WebDriverWait(cdriver(), timeout).until(EC.element_to_be_clickable((By.XPATH, xpath)))

def waitForClickable(element, timeout=5) :
    return WebDriverWait(cdriver(), timeout).until(EC.element_to_be_clickable(element))

def safe_print(text):
    try: 
        print(text)
    except Exception:   #pylint: disable=broad-except
        None            #pylint: disable=pointless-statement

def safe_str(obj):
    try:
        return str(obj)
    except UnicodeEncodeError:
        return str(obj.encode('utf-8', 'ignore'))
    return ""

def safe_try_(test_function, *args):
    try:
        return test_function(*args)
    except Exception:   #pylint: disable=broad-except
        None            #pylint: disable=pointless-statement
    return None

def set_text(xpath, text, ctrl_a=False, enter=False):
    field = waitForXpath(xpath, 8)
    field.clear()
    if ctrl_a:
        field.send_keys(Keys.CONTROL + 'a')
    field.send_keys(text)
    if enter:
        field.send_keys(Keys.ENTER)


def assert_xpath_absents(xpath, timeout, assert_msg=""):
    # asserts if element found
    # please note that presence_of_element_located() is used here instead of visibility_of_element_located()
    found = True
    try:
        WebDriverWait(cdriver(), timeout).until(EC.presence_of_element_located((By.XPATH, xpath)))
    except: # pylint: disable=bare-except
        found = False
    assert not found, assert_msg

def safe_check_element(xpath, exists, warnings) :
    e = len(get_elements(xpath))>0
    if e != exists :  # if not found element but should be
        if exists :
            print("Failed to find element `{0}`.\n{1}".format(xpath, warnings))
        else:
            print("Found element `{0}`.\n{1}".format(xpath, warnings))
    return e != exists

def safe_assert_equal(val1, val2, message=""):
    try :
        assert_equal(val1, val2, message)
    except Exception as err:   #pylint: disable=broad-except
        print(err)
        create_screenshot(3)
        return True
    return False

def safe_assert_in(val1, val2, message=""):
    try :
        assert_in(val1, val2, message)
    except Exception as err:   #pylint: disable=broad-except
        print(err)
        create_screenshot(3)
        return True
    return False
