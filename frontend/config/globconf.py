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
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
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

    elements = get_elements(xpath)

    if elements:
        return elements[0]


def wait_until(
    condition,
    message,
    xpath_or_element,
    timeout = 15,
    wait_method = WebDriverWait.until):
    """
    General wait, for either xpath or an element, with a specified condition.
    """

    if isinstance(xpath_or_element, str):

        locator = (By.XPATH, xpath_or_element)
        locator_str = 'xpath'

    else:

        locator = xpath_or_element
        locator_str = 'element'

    try:

        return (

            wait_method(

                WebDriverWait(
                    cdriver(), timeout),

                condition(
                    locator)))

    except TimeoutException:

        create_screenshot(3)

        safe_print(
            message.format(locator_str = locator_str) +
            f': {repr(xpath_or_element)}')

        raise


def wait_until_not(*args, **kwargs):

    return (
        wait_until(
            *args,
            **kwargs,
            wait_method = WebDriverWait.until_not))


def with_click(f):
    """
    Transforms an element getter function by adding a clicking of the result.

    On ElementClickInterceptedException (commonly from a sticky pagination
    bar or fixed footer overlapping the target Y coordinate), scroll the
    target to viewport center and retry once. Normal-path behavior is
    unchanged; only intercepted clicks trigger the scroll-and-retry.
    """

    def f_click(*args, **kwargs):

        element = f(*args, **kwargs)
        try:
            element.click()
        except ElementClickInterceptedException:
            cdriver().execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", element)
            element.click()

        return element

    return f_click


def wait_clickable(*args, **kwargs):

    return (
        wait_until(
            EC.element_to_be_clickable,
            'Failed to find clickable {locator_str}',
            *args,
            **kwargs))


wait_clickable_click = with_click(wait_clickable)


def wait_present(*args, **kwargs):

    return (
        wait_until(
            EC.presence_of_element_located,
            'Failed to find present {locator_str}',
            *args,
            **kwargs))


def wait_not_present(*args, **kwargs):

    return (
        wait_until_not(
            EC.presence_of_element_located,
            'Failed to wait for not present {locator_str}',
            *args,
            **kwargs))


def waitForXpath(*args, before = 0.3, **kwargs):

    return (
        wait_until(
            EC.visibility_of_element_located,
            'Failed to find visible {locator_str}',
            *args,
            **kwargs))


def waitForXpathDisappear(*args, **kwargs):

    return (
        wait_until_not(
            EC.visibility_of_element_located,
            'Failed to wait for {locator_str} to disappear',
            *args,
            **kwargs))


wait_visible = waitForXpath
wait_not_visible = waitForXpathDisappear


wait_visible_click = with_click(wait_visible)


def wait_visibles(*args, **kwargs):

    return (
        wait_until(
            EC.visibility_of_all_elements_located,
            'Failed to find visible {locator_str}',
            *args,
            **kwargs))


def wait_invisible(*args, **kwargs):

    return (
        wait_until(
            EC.invisibility_of_element_located,
            'Failed to find invisible {locator_str}',
            *args,
            **kwargs))


def try_(test_function, *args):
    try:
        return test_function(*args)
    except Exception as err:
        create_screenshot(3)
        safe_print(err)
        raise


def click(element):
    element.click()


def scroll_to(xpath_or_element):

    element = (
        wait_visible(xpath_or_element)
            if isinstance(xpath_or_element, str) else
        xpath_or_element)

    cdriver().execute_script('return arguments[0].scrollIntoView({block: "center"});', element)

    return element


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


def assert_xpath_absents(
    xpath,
    timeout = 15,
    assert_msg = ''):

    # asserts if element is still present in the specified timeout

    found = False

    try:
        wait_not_present(xpath, timeout = timeout)
    except: # pylint: disable=bare-except
        found = True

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
