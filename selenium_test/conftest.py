import os

import allure
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="select browser")

@pytest.fixture
def browserInstance(request):
    browser = request.config.getoption("--browser_name")
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("start-maximized")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("headless")
        driver = webdriver.Firefox(options=options)

    #隐式等待 implicitlyWait
    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    yield driver

    driver.close()


# pytest hook: 获取测试执行结果
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # 只处理测试用例执行阶段的失败
    if report.when == "call" and report.failed:

        driver = item.funcargs.get("browserInstance")

        if driver:
            # 截取当前浏览器页面
            screenshot = driver.get_screenshot_as_png()

            # 将截图添加到 Allure Report
            allure.attach(
                screenshot,
                name="Failed Screenshot",
                attachment_type=allure.attachment_type.PNG
            )