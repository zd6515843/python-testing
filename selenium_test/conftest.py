import os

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


"""
pytest_runtest_makereport(item) 钩子函数
这个函数会在每个测试用例的每个[执行阶段]结束后被调用。
执行阶段：一个完整的测试流程会被拆分为 3 个阶段，该函数会相应地被触发 3 次：
[setup：前置操作]（如 Selenium/Playwright 启动浏览器、打开网页）。
[call：测试主体]（执行具体的页面元素定位、点击、输入和断言）。
[teardown：]后置操作（如关闭浏览器、释放资源）。
参数 item：代表当前的测试用例对象。
通过它可以获取用例的元数据， 比如用例名称（item.name）、文件路径，
或者通过 item.function.__doc__ 获取写在测试函数里的文档注释（用例描述）
"""
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extras', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            diverInstance = item.funcargs.get("browserInstance")
            if diverInstance is not None:
                reports_dir = os.path.join(os.getcwd(), 'report')

                # 期望文件名：用例文件名(.py) + 参数，例如 test_e2e_framework[user_info0].png
                path_part, _, test_part = report.nodeid.partition("::")
                file_base = os.path.splitext(os.path.basename(path_part))[0]
                import re
                # m = re.search(r'\[.*\]', test_part)
                # params = m.group(0) if m else ''
                safe_name = file_base + '.' + test_part  # -> test_e2e_framework.test_e2e[user_info0]

                file_name = os.path.join(reports_dir, safe_name + ".png")
                os.makedirs(reports_dir, exist_ok=True)
                print("file name is " + file_name)
                try:
                    ok = diverInstance.get_screenshot_as_file(file_name)
                    if not ok:
                        print("截图未生成: " + file_name)
                except Exception as e:
                    print("截图异常: " + str(e))
                else:
                    if os.path.exists(file_name):
                        import base64
                        with open(file_name, "rb") as f:
                            img_b64 = base64.b64encode(f.read()).decode("utf-8")
                        html = (
                                   '<div><img src="data:image/png;base64,%s" '
                                   'alt="screenshot" style="width:304px;height:228px;'
                                   'onclick="window.open(this.src)" align="right"/></div>'
                               ) % img_b64
                        extra.append(pytest_html.extras.html(html))
                        report.extras = extra