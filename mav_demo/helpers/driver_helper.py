import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChOptions
from selenium.webdriver.firefox.options import Options as FFOptions

def build_chrome():

    """
    Returns Chrome driver with 1920x1080 resolution.
    """

    options = ChOptions()
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(options=options)

def build_firefox():
    
    """
    Returns Firefox driver with 1920x1080 resolution.
    """

    options = FFOptions()
    options.add_argument("--window-size=1920,1080")
    return webdriver.Firefox(options=options)

def build_headless_chrome():
   
    """
    Returns headless Chrome driver with 1920x1080 resolution.
    """

    options = ChOptions()
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(options=options)

def build_headless_firefox():
    
    """
    Returns headless Firefox driver with 1920x1080 resolution.
    """

    options = FFOptions()
    options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Firefox(options=options)

BUILDERS = {
    "chrome" : build_chrome, "ch" : build_chrome,
    "firefox" : build_firefox, "ff" : build_firefox,
    "headless_chrome" : build_headless_chrome,
    "headless_firefox" : build_headless_firefox
}

def create_driver(browser: str):
    
    """
    Returns the driver based on the 'browser' variable.
    """
    
    browser = browser.lower()

    if browser not in BUILDERS:
        raise ValueError(f"Unsupported browser {browser}. Supported {sorted(BUILDERS)}")
    driver = BUILDERS[browser]()
    return driver