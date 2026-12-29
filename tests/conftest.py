import pytest


# Keep Playwright's default settings and change the browser window size.
@pytest.fixture
def browser_context_args(browser_context_args):
    context_args = browser_context_args.copy()
    context_args["viewport"] = {"width": 1920, "height": 1080}
    return context_args
