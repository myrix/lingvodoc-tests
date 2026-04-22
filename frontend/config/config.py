# -*- coding: utf-8 -*-

import ast
import requests
import webtest

from globconf import *
from locale_config import *

portal_server_url = os.environ.get("PORTAL_SERVER_URL")
if portal_server_url is not None:
    server_url = portal_server_url
else:
    server_url = "http://83.149.198.62"

locale_option = "--lang=" + locale
if locale == 'en':
    language_tag = "en-US, en"
else:
    language_tag = "ru-RU, ru"

platfrom = "windows"
driver = None
screen_recorder = None
browser = os.getenv("SELENIUM_BROWSER", "")   #  no default browser
admin = "modis"
username = "julianor"
init_login = os.getenv("SELENIUM_LOGIN", username)
# e.g. PASSWORD_DICT="{'julianor': '<...>', 'modis': '<...>'}"
password_dict = ast.literal_eval(os.getenv("PASSWORD_DICT", "{}"))
password = "G59TVXu2unvbtg"
admin_name = 'Администратор'
normanskaya = 'Норманская Юлия Викторовна'
# required for curl commands
app = None

def setup_module():
    global driver
    global screen_recorder
    global browser
    global app
    browser = os.getenv("SELENIUM_BROWSER", "")   #  no default browser

    if browser == "firefox":
        firefox_options = FirefoxOptions()
        firefox_options.headless = True
        capabilities = webdriver.DesiredCapabilities().FIREFOX
        capabilities['acceptInsecureCerts'] = True
        profile = webdriver.FirefoxProfile()
        profile.set_preference('intl.accept_languages', language_tag)
        profile.set_preference('dom.webnotifications.enabled', False)
        driver = webdriver.Firefox(firefox_profile=profile, capabilities=capabilities, firefox_options=firefox_options)

    else:
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--window-size=1920x1080")
        chrome_options.add_argument("--enable-precise-memory-info")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument('--ignore-certificate-errors')
        if os.environ.get("HEADLESS", ""):
            chrome_options.add_argument("--headless")
        chrome_options.add_argument(locale_option)
        # DEBUG_WEBDRIVER=1 enables verbose chromedriver + Chrome logs
        # for flakiness investigation (plans/2026_04_21_test_stability/).
        # Off by default — adds significant log volume.
        if os.environ.get("DEBUG_WEBDRIVER", ""):
            from selenium.webdriver.chrome.service import Service
            import time as _time
            # Per-session log paths: each setup_module() creates a fresh
            # chromedriver + Chrome process, and a fixed --log-path
            # truncates on every new spawn. Unique paths per session are
            # required to preserve logs across an 88-file suite run.
            log_dir = os.environ.get("WEBDRIVER_LOG_DIR", "/tmp/webdriver-logs")
            os.makedirs(log_dir, exist_ok=True)
            # Millisecond timestamp is unique enough; setup_module calls are
            # separated by seconds, not milliseconds.
            _ts = int(_time.time() * 1000)
            cd_log = os.path.join(log_dir, "chromedriver-%d.log" % _ts)
            ch_log = os.path.join(log_dir, "chrome-%d.log" % _ts)
            crash_dir = os.path.join(log_dir, "crashes-%d" % _ts)
            service = Service(service_args=[
                "--verbose",
                "--log-path=" + cd_log,
            ])
            chrome_options.add_argument("--enable-logging")
            chrome_options.add_argument("--v=1")
            chrome_options.add_argument("--log-file=" + ch_log)
            chrome_options.add_argument("--crash-dumps-dir=" + crash_dir)
            driver = webdriver.Chrome(options=chrome_options, service=service)
        else:
            driver = webdriver.Chrome(options=chrome_options)
        if os.getenv("test_video", "").lower() == "true":
            from tempfile import gettempdir
            from screen_recorder import ScreenRecord
            output_file = os.path.join(os.getenv("WORKSPACE", gettempdir()), "test_video.mp4")
            screen_recorder = ScreenRecord(driver=driver, file_name=output_file)
            screen_recorder.record_screen()

    try:
        driver.set_page_load_timeout(16)
        driver.maximize_window()
        driver.set_window_size(1920, 1080)
        driver.delete_all_cookies()
        driver.get(server_url)

        waitForXpath("//div[@id='root']", 10)
        login(init_login)

    except: # pylint: disable=bare-except
        # A setup_module failure used to silently call teardown_module and
        # continue, leaving config.driver bound to a dead handle. Every
        # subsequent test in the file then hit urllib3 MaxRetryError in
        # 0.001s, obscuring the real cause of the failure.
        # Fix: emit a prominent banner + propagate the exception so nose
        # marks each test in the file with the actual setup exception
        # (traceback intact) rather than the downstream cascade symptom.
        # teardown_module() is still called FIRST so the chromedriver
        # is released cleanly; otherwise the next file's setup_module
        # may face port collisions or a leaked process.
        # Context: plans/2026_04_21_test_stability/ Chunk 5.
        import traceback as _tb
        import sys as _sys
        _sys.stderr.write(
            "\n" + "=" * 70 + "\n"
            "!! setup_module FAILED (module=%s)\n"
            "!! Tests in this file will be errored with setup failure.\n"
            % __name__
            + "=" * 70 + "\n"
            + _tb.format_exc()
            + "=" * 70 + "\n")
        _sys.stderr.flush()
        teardown_module()
        raise

    app = webtest.TestApp(server_url)

def wait_for_languages(attempt = 0):
    if attempt > 5:
        print("lots of problems with getting languages")
        return
    try:
        waitForXpath("//div[text() = 'Languages (English)']", 40)
    except TimeoutException:
        driver.get(server_url)
        waitForXpath("(//div[@id='root'])", 10)
        time.sleep(2) #do not remove
        wait_for_languages(attempt + 1)


def teardown_module():
    if screen_recorder is not None:
        screen_recorder.stop_recording()
    driver.quit()

def enter_credentials(user, pwd, attempt = 0):
    if attempt > 4:
        print("lots of problems with log-in, exiting")
        return
    user_input = waitForXpath("//input[@name = 'login']", 8)
    user_input.clear()
    user_input.send_keys(user)
    pw_input = waitForXpath("//input[@name = 'password']", 8)
    pw_input.clear()
    pw_input.send_keys(pwd)
    field_login_value = waitForXpath("//input[@name = 'login']", 8).get_attribute("value")
    field_pw_value = waitForXpath("//input[@name = 'password']", 8).get_attribute("value")
    #enter credentials again if they becomes empty
    if field_login_value == '' or field_pw_value == '':
        enter_credentials(user, pwd, attempt + 1)

def login(user, pwd=password):
    pwd = password_dict.get(user, pwd)
    #TBD: improve code
    waitForXpath("//div[text() = 'Sign In']", 15).click()
    please_sign = "//h1[text() = 'Please sign in']"
    waitForXpath(please_sign, 15)
    ##476
    assert_equal(len(get_elements(please_sign)), 1, "Sign-in dialog must be the only one")
    ##
    enter_credentials(user, pwd)
    #waitForXpathDisappear("//form//button[text() = 'Submit' and contains(@class, 'disabled')]", 15)
    waitForXpath("//form//button[@id = 'login-button' and not(contains(@class, 'disabled'))]").click()
    '''
    if user == 'julianor':
        user_name_to_verify = 'Норманская Юлия Викторовна'
        waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_name_to_verify + "']", 15)
    else:
        user_name_to_verify = 'Администратор'
    '''
    waitForXpath("//span[@class='top_menu__signed-user']", before=1)


def logout():

    if not get_element("//span[@class='top_menu__signed-user']"):
        return

    wait_visible_click("//div[@class = 'right menu']/div")
    wait_visible_click("//a[text() = 'Sign out']")

    wait_visible("//div[text() = 'Sign In']")


def click_signed_user_in_top_menu(user_name):
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_name + "']", 10).click()

def click_submenu_command(user_name, command):
    #click user_name in top menu and from dropdown menu select command
    click_signed_user_in_top_menu(user_name)
    waitForXpath("//div[contains(@class, 'top_menu')]//*[text() = '" + command + "']", 10).click()

def click_menu(menu_name):
    waitForXpath(f"//a/label[text() = '{menu_name}']", 10, before=1).click()

def open_lexical_view(dictionary, table_is_empty=False):
    #open Language databases
    open_lang_db_dictionaries()
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Dictionaries')]", 10).click()

    waitForXpath("//li/div/span[contains(text(),'" + dictionary + "')]", 60).click()
    waitForXpath("//li/div/span[contains(text(),'" + dictionary + "')]/..//div//a[text() = 'Lexical Entries']",
                 10).click()
    waitForXpath("//a[starts-with(text(), 'View published')]", 10)
    #wait for a table appearance
    if not table_is_empty:
        waitForXpath("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 60)

def open_lang_db_dictionaries():
    submenu(Language_databases, 'Dictionaries')

def open_lang_db_corpora_all():
    submenu(Language_databases, 'Language corpora')

def click_lexical_properties():
    #TBD: improve (add parameters)
    # Can't click 'Lexical Entries' menu until table is loaded, dimmer is in the way.
    waitForXpath("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 60)
    wait_for_successful_click("//div[contains(text(),'Lexical Entries')]", 20, scroll=False)
    waitForXpath("//div[contains(text(),'Lexical Entries')]/..//span[text() = 'Properties']", 15).click()

def open_lexical_properties(dictionary, table_is_empty=False):
    open_lexical_view(dictionary, table_is_empty)
    click_lexical_properties()


def open_paradigms(dictionary):
    waitForXpath("//li/div/span[contains(text(),'" + dictionary + "')]", 60).click()
    #click view ->
    waitForXpath("//li/div/span[contains(text(),'" + dictionary + "')]/..//div//a[text() = 'Paradigms']", 10).click()

def maps_search(search_string):
    search_element = waitForXpath("//input[@placeholder='Search string...']", 20)
    search_element.clear()
    search_element.send_keys(search_string)
    waitForXpath("//button[text() = 'Search']", 8).click()
    waitForXpath("//div[contains(text(),'Found')]", 15)

def click_tasks_button():
    waitForXpath("//img[@class = 'icon-tasks']").click()

def close_tasks_by_x():
    #close tasks sidebar by clicking on [x]
    waitForXpath("//div/button/i[@class = 'lingvo-icon-close']").click()

def open_initial_page():
    # Go to initial page with languages list
    waitForXpath("//span[text() = 'Lingvodoc 3.0']", 10).click()
    waitForXpath("//a/label[contains(text(),'Language databases')]", 10)

def open_tools(command):
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    # Can't click Tools until table is loaded, dimmer is in the way.
    waitForXpath("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 60)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    # Disambiguation with a parent div in case there's another div with command's text on the page.
    waitForXpath("//div[contains(@class, 'menu')]/div[contains(text(), '" + command + "')]", 30).click()


def close_dialog_x(wait_to_close = False):

    xpath = (
        "//i[contains(@class, 'close icon')]")

    wait_visible_click(xpath)

    if wait_to_close:
        wait_not_visible(xpath)


def click_button_in_dialog(button_name, wait_to_close = False):

    xpath = (
        "//div[@class='actions']//button[text() = '" + button_name + "']")

    wait_visible_click(xpath)

    if wait_to_close:
        wait_not_visible(xpath)


def submenu(main_menu, sub_menu):

    click_menu(main_menu)
    wait_visible_click(f"//a/label[text() = '{sub_menu}']")


def open_dictionaries():

    submenu('Dashboard', 'Dictionaries')

    # UI drift mitigation (2026-04-24): a "Favorite dictionaries" tab was
    # added as the page's default active tab. Tests historically assumed
    # "My dictionaries" was the default (see e.g. test_undo_remove_perspective,
    # delete_dictionary). Explicitly click "My dictionaries" so all
    # open_dictionaries() callers see the same list they did before the UI
    # change. Semantic-ui Tab renders menuItem as <a class="item">Text</a>.
    wait_visible_click("//a[contains(@class, 'item') and text() = 'My dictionaries']")

    # waiting for the page to load
    waitForXpath(
        "//div[contains(@class, 'active tab lingvo-tab__pane')]" +
        "/div/div/div[@role = 'list' and count(./div[@role = 'listitem']) > 0]")


def delete_dictionary(dictionary_name):
    xpath_to_dic = f"//div[@class = 'divider text' and text() = '{dictionary_name}']"
    open_initial_page()
    open_dictionaries()
    #in My dictionaries tab
    waitForXpath(xpath_to_dic, 35)

    while (dics := get_elements(xpath_to_dic)):

        dics[0].click()
        wait_visible_click("//div[@class = 'menu transition visible']//div[text() = 'Remove dictionary']")

        # Confirm deletion by clicking OK in Confirmation dialog, wait for dialog to close.

        click_button_in_dialog("OK", wait_to_close = True)

        # Wait until dictionary is deleted.

        WebDriverWait(cdriver(), 15).until(
            lambda driver:
                len(get_elements(xpath_to_dic)) < len(dics))

    assert_equal(len(get_elements(xpath_to_dic)), 0, "there should be no dictionary in the list")

def open_corpora():
    submenu('Dashboard', 'Corpora')
    # waiting for the page to load
    waitForXpath(
        "//div[contains(@class, 'active tab lingvo-tab__pane')]/div/div/div[@role = 'list' and count(./div[@role = 'listitem']) > 0]",
        10)

def delete_corpus(corpus_name):
    open_initial_page()
    open_corpora()
    #in My corpora tab
    waitForXpath("//div[text() = '" + corpus_name + "']", 35).click()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = 'Remove dictionary']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    #verify corpora has been deleted
    waitForXpathDisappear("//div[text() = '" + corpus_name + "']", 30)
    assert_equal(len(get_elements("//div[text() = '" + corpus_name + "']")), 0, "there should be no corpora in the list")

def check_text_of_element(xpath, timeout, regex, assert_msg=""):
    element = waitForXpath(xpath, timeout)
    match = re.match(regex, element.text)
    assert_is_not_none(match, assert_msg)


def wait_for_successful_click(xpath, timeout = 15, scroll = True):

    start_time = time.time()
    current_timeout = timeout

    exception = None

    while current_timeout > 0:

        element = waitForXpath(xpath, current_timeout)

        current_timeout = (
            timeout - (time.time() - start_time))

        # Waiting until in viewport and unobstructed.
        # https://medium.com/bliblidotcom-techblog/how-to-create-custom-expectedcondition-to-check-whether-an-element-within-web-viewport-not-on-fad42bc4d0f9.

        WebDriverWait(cdriver(), current_timeout).until(
            lambda driver:
                driver.execute_script(
                    """
                    var element = arguments[0];
                    var rect = element.getBoundingClientRect();

                    if (rect.top < 0 ||
                        rect.left < 0 ||
                        rect.bottom > (window.innerHeight || document.documentElement.clientHeight) ||
                        rect.right > (window.innerWidth || document.documentElement.clientWidth))                    
                    {
                        if (arguments[1])
                            element.scrollIntoView({behaviour: 'instant', block: 'center'});

                        return false;
                    }

                    var cx = rect.left + rect.width / 2;
                    var cy = rect.top + rect.height / 2;
                    var el = document.elementFromPoint(cx, cy);

                    for(; el; el = el.parentElement)
                        if (el === element)
                            return true;

                    if (arguments[1])
                        element.scrollIntoView({behaviour: 'instant', block: 'center'});

                    return false;
                    """,
                    element,
                    scroll))

        current_timeout = (
            timeout - (time.time() - start_time))

        # Getting element anew in case the page changes under us, e.g. because of some timed transition.

        try:
            waitForXpath(xpath, current_timeout).click()
            return

        except ElementClickInterceptedException as e:
            exception = e

        current_timeout = (
            timeout - (time.time() - start_time))

    if exception is not None:
        raise exception


def get_xpath_from_element(element):
    return driver.execute_script("gPt=function(c){if(c.id!==''){return'id(\"'+c.id+'\")'}if(c===document.body){return c.tagName}var a=0;var e=c.parentNode.childNodes;for(var b=0;b<e.length;b++){var d=e[b];if(d===c){return gPt(c.parentNode)+'/'+c.tagName.toLowerCase()+'['+(a+1)+']'}if(d.nodeType===1&&d.tagName===c.tagName){a++}}};return gPt(arguments[0]);", element)


def generate_unique_name(length=7):
    return uuid.uuid4().hex[:length]


def post_json_check_moved(path, params_json, **kwargs):

    res = (

        app.post_json(
            path,
            params_json,
            **kwargs))

    if res.status_code == 301:

        res = (

            requests.post(
                res.headers['Location'],
                json = params_json,
                verify = False,
                **kwargs))

    return res


def get_auth_header(plogin, ppassword = password):

    ppassword = (
        password_dict.get(plogin, ppassword))

    result = (

        post_json_check_moved(
            '/api/signin',
            {'login': plogin, 'password': ppassword}))

    headers = str(result.headers)

    auth_tkt  = re.match('.*(auth_tkt[^;]*).*', headers).group(1)
    client_id = re.match('.*(client_id=\d+).*', headers).group(1)
    locale_id = re.match('.*(locale_id=\d+).*', headers).group(1)

    return f'{locale_id}; {auth_tkt}; {client_id}'


def get_admin_header():
    return get_auth_header(admin, password)


def my_file_search(search_string):
    search_input = waitForXpath("//input[@placeholder = '" + Search + "']")
    search_input.clear()
    search_input.send_keys(search_string)
    waitForXpath("//table/tbody/tr/td/a[text() = '" + search_string + "']")


def waiting_for_table_to_appear():
    waitForXpath("//th//li/label[contains(text(), 'Word')]", 15)

def search_for(search_string):
    search_element = waitForXpath("//form//input[@placeholder='Search']", 20)
    search_element.clear()
    search_element.send_keys(search_string)
    time.sleep(1)
    ActionChains(driver).send_keys(Keys.RETURN).perform()
    time.sleep(1)


def dashboard_create_dictionary_open():
    submenu('Dashboard', 'Create dictionary')
    waitForXpath("//div[contains(@class,'ui header') and text() = 'Please, select the parent language']", 30)


def dashboard_create_corpus_open():
    submenu('Dashboard', 'Create corpus')
    waitForXpath("//div[contains(@class,'ui header') and text() = 'Please, select the parent language']", 40)


def select_parent_language(parent_language):
    #verify languages loaded
    waitForXpath("//span[text() = '" + parent_language + "']/../..//button[text() = 'Select']", 30).click()
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    #verify that dictionary name and metadata is opened
    waitForXpath("//div[text() = 'Add one or more translations']")

def dictionary_name_and_metadata(dictionary_name):
    #add more translation click Add button
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(dictionary_name)
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that add perspective is opened
    waitForXpath("//div[text() = 'Add one or more perspectives']")

def dictionary_markup_perspective_add(perspective_name):
    #add perspective
    waitForXpath("//button[text() = 'Add perspective']").click()
    time.sleep(1)
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter perspective translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(perspective_name)

    #add new column
    waitForXpath("//button[text() = 'Add new column']").click()
    #select markup
    waitForXpath(
        "//div[text() = 'Fields']/following-sibling::div//div[contains(@class, 'ui search selection dropdown')]").click()
    time.sleep(1)
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Markup (Markup)']").click()
    #verify Create appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Create']").click()
    time.sleep(1)
    #verify that dictionary created
    waitForXpath("//div[text() = 'Dictionary created']")


def corpus_perspective_add(perspective_name, dont_create=None):

    #add perspective
    waitForXpath("//button[text() = 'Add perspective']").click()
    waitForXpath("//button[text() = 'Add']").click()

    #enter perspective translation field
    input_field = waitForXpath("//div[contains(@class,'ui action')]//input[1]")
    input_field.clear()
    input_field.send_keys(perspective_name)

    if dont_create:
        return

    # Wait for loaded field template.
    wait_visible("//div[contains(text(), 'Sound (Sound)')]")

    #verify Create appeared
    wait_clickable_click("//button[contains(text(), 'Create')]")

    #verify that corpus created
    wait_clickable("//div[text() = 'Corpus created']")


def wait_for_compute_results(timeout_analysis, timeout_compute):

    #click Compute button
    wait_clickable_click("//button[text() = 'Compute']", timeout_compute)

    waitForXpath(
        "//div[@class = 'actions']" +
        "//button[contains(@class, 'disabled')]" +
        "/span[contains(text(), 'Computing')]")

    waitForXpath(
        "//div[@class = 'actions']" +
        "//button[contains(@class, 'ui button lingvo-button-violet') and text() = 'Compute']",
        timeout_analysis)


def create_valency_data(perspective_name, init_text='Please select perspective.'):
    waitForXpath(f"//div[text() = '{init_text}']").click()
    time.sleep(1)
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(perspective_name, Keys.ENTER)
    #click Create valency button if it is avaiable
    create_valency = get_element("//button[contains(text(), 'Create valency data')]")
    if create_valency:
        create_valency.click()
        return True


def open_my_files():

    wait_visible_click("//div[@class = 'right menu']/div[contains(@class, 'user')]")
    wait_visible_click("//a[text() = 'My files']")


def upload_file_in_my_file(file_name, file_type):

    open_my_files()

    input_element = (
        wait_present("//input[@id='file-select']"))

    input_element.send_keys(

        os.path.join(
            os.getcwd(), 'files', file_name))

    # Select file type.

    wait_visible_click(
        "//table//div[contains(@class, 'basic button dropdown')]")

    wait_visible_click(
        f"//table//div[contains(@class, 'visible menu transition')]"
        f"//span[text() = '{file_type}']")

    # Click upload, wait for success message.

    wait_clickable_click(
        "//table/thead/tr[1]/th/button[text() = 'Upload']")

    wait_visible(
        "//div[contains(text(), 'Upload successful')]", 30)


def remove_uploaded_file(file_name):

    my_file_search(file_name)

    #click remove button
    waitForXpath("//table/tbody/tr[1]//button[text() = 'Remove']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")

    # Wait for confirmation message.

    waitForXpath("//div[contains(@class,'ui green') and text() = 'Remove successful']")


def search_translation(
    gist_name,
    case_sensitive = False,
    wait_to_add_new = True):

    set_text("//input[@placeholder='Search']", gist_name)
    filter_element = wait_visible("//input[@placeholder='Search']")

    if case_sensitive:
        wait_visible_click("//label[text()='Case-sensitive']")
    else:
        filter_element.send_keys(Keys.ENTER)

    # Wait for the search to load.

    if wait_to_add_new:
        wait_visible("//button[text() = 'Add new translation gist']")


def open_tools_valency():
    submenu('Tools', 'Verb valency')
    waitForXpath("//div[text() = 'Please select perspective.']", 60)


def upload_and_apply_parser(corpus_url, parser_file, parser_name):
    table_xpath = "//table[contains(@class, 'lingvo-perspective-table')]"
    thead_xpath = "/thead/tr[1]/th"
    tcell_xpath = "/tbody/tr[1]/td"
    cell = ""

    # open the corpus
    config.driver.get(corpus_url)
    waitForXpath(table_xpath, 20, before=1)
    waitForXpath("//button[text() = 'Add lexical entry']").click()

    # in table get the needed cell with '+' icon
    num_cols = len(get_elements(table_xpath + thead_xpath))
    for i in range(num_cols):
        if get_element(f"{table_xpath}{thead_xpath}[{i+1}]//label[text() = 'Markup']"):
            cell = f"{table_xpath}{tcell_xpath}[{i+1}]"
            break

    waitForXpath(f"{cell}//button/i[contains(@class, 'lingvo-icon_plus')]").click()
    waitForXpath(f"{cell}//input[@type = 'file']", before=1).send_keys(os.getcwd() + "/files/" + parser_file)
    waitForXpath(f"{cell}//button/i[contains(@class, 'lingvo-icon_power')]", before=1).click()
    modal = "//div[contains(@class, 'lingvo-modal2')]"
    waitForXpath(f"{modal}//div[text() = 'Select parser']").click()
    waitForXpath(f"{modal}//span[text() = '{parser_name}']").click()
    waitForXpath(f"{modal}//button[text() = 'Execute']").click()
    waitForXpath(f"{modal}//button[text() = 'Close']").click()
    # wait for the task successfully finished
    click_tasks_button()
    waitForXpath("(//div[@class = 'lingvo-task'])[1]//div[contains(@class, 'lingvo-task__label_success')]", 60, before=1)
    waitForXpath("//button[not(contains(@class, 'disabled')) and text() = 'Clear completed']", before=1).click()
    # verify new parser
    parser_xpath = f"{cell}//div[contains(@class, 'lingvo-parser-buttons-group')]/button[text() = '{parser_name}']"
    refresh()
    waitForXpath(parser_xpath)
    return parser_xpath

def check_localization(root_xpath="//div[contains(@class, 'sc-ieecCq ')]/..",
                       to_exclude=[], click_before=[], click_after=[],
                       comment=""):
    #to do smth before and after the main process
    def click(to_click=[]):
        for xpath in to_click:
            get_element(xpath).click()
            time.sleep(1)
        time.sleep(1)

    #switch localization
    def switch_lang(lang='gb'):
        waitForXpath("//div[contains(@class, 'top_menu__item_locale')]", 15).click()
        waitForXpath(f"//i[@class = '{lang} flag']", before=1).click()
        time.sleep(1)
        #refresh()

    #main
    pure_text = {}
    for lang in 'gb', 'ru':
        switch_lang(lang)
        click(click_before)

        visual_elem = waitForXpath(root_xpath, 30)
        input_elem = get_elements(f"{root_xpath}//input")
        hidden_elem = get_elements(
            f"{root_xpath}//div[contains(@class, 'menu transition')]/a | \
              {root_xpath}//div[contains(@class, 'menu transition')]/div"
        )

        visual_text = re.split('\t|\n|, ', visual_elem.get_attribute('innerText'))
        input_plhd = [elem.get_attribute('placeholder') for elem in input_elem]
        hidden_text = [elem.get_attribute('innerText') for elem in hidden_elem]
        text_pool = visual_text + input_plhd + hidden_text

        exclude_text = ["id"]
        for xpath in to_exclude:
            exclude_elem = get_elements(root_xpath + xpath)
            for elem in exclude_elem:
                exclude_text += re.split('\t|\n|, ', str(elem.get_attribute('innerText')))

        # exclude None, only-digits, empty strings and web-paths
        pure_text[lang] = set([text for text in text_pool if text
                               and any(ch.isalpha() for ch in text)
                               and not re.match('^http[^ ]+$', text)])

        pure_text['gb'] &= pure_text[lang] - set(exclude_text)
        click(click_after)
    switch_lang()

    with open('out.txt', 'w', encoding='utf-8') as f:
        print(text_pool, file=f)
        print(exclude_text, file=f)
        print(pure_text['gb'], file=f)

    assert not(pure_text['gb']), f"[{comment}] These phrases are not translated: {pure_text['gb']}"


def wait_record_frame_or_screenshot():
    """
    Waits until a new frame was recorded, if we have an active video recording, or creates a screenshot
    otherwise.
    """

    if screen_recorder is not None:

        # Waiting two times, for the current frame to finish, and then for a new one.

        screen_recorder.wait_frame()
        screen_recorder.wait_frame()

    else:

        create_screenshot()

