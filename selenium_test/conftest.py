import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="select browser"
    )


@pytest.fixture
def browserInstance(request):
    browser = request.config.getoption("--browser_name")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        prefs = {
            "profile.password_manager_leak_detection": False,  # 核心：禁用泄露检测
        }
        options.add_experimental_option("prefs", prefs)

        # Linux Jenkins Docker 环境使用 Headless 模式
        if os.path.exists("/usr/bin/chromium"):
            options.binary_location = "/usr/bin/chromium"
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")

            service = Service("/usr/bin/chromedriver")
            driver = webdriver.Chrome(
                service=service,
                options=options
            )
        else:
            # 本地 Mac 等环境
            options.add_argument("--start-maximized")
            service_obj = Service("/Users/zhangdong/Downloads/chromedriver-mac-arm64/chromedriver")
            driver = webdriver.Chrome(options=options,service=service_obj)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    try:
        yield driver
    finally:
        # 完整关闭浏览器及其相关进程
        driver.quit()


# pytest hook: 获取测试执行结果
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # 只处理测试用例执行阶段的失败
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browserInstance")

        if driver:
            screenshot = driver.get_screenshot_as_png()

            allure.attach(
                screenshot,
                name="Failed Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
