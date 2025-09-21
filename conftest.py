import configuration

def pytest_report_header(config):
    return f"🔗 Probando contra: {configuration.URL_SERVICE}{configuration.CREATE_USER_PATH}"
