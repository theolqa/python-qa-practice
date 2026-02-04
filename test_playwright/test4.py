from test_playwright.functions import check_time


# @check_time
# def test(driver_demoqa):
#     driver_demoqa.goto(
#         url = "/buttons",
#         timeout=60000,
#         wait_until = "load"
#     )
#
#     button_loc = "button[id='doubleClickBtn']"
#     text_loc = "#doubleClickMessage"
#
#     driver_demoqa.locator(button_loc).dblclick()
#     text = driver_demoqa.locator(text_loc).text_content()
#     assert text == "You have done a double click"

# @check_time
# def test(driver_demoqa):
#     driver_demoqa.goto(
#         url = "/buttons",
#         wait_until = "domcontentloaded"
#     )
#
#     button_loc = "button[id='doubleClickBtn']"
#     text_loc = "#doubleClickMessage"
#
#     driver_demoqa.locator(button_loc).dblclick()
#     text = driver_demoqa.locator(text_loc).text_content()
#     assert text == "You have done a double click"

# @check_time
# def test(driver_demoqa):
#     driver_demoqa.goto(
#         url = "/buttons",
#         wait_until = "commit"
#     )
#
#     button_loc = "button[id='doubleClickBtn']"
#     text_loc = "#doubleClickMessage"
#
#     driver_demoqa.locator(button_loc).dblclick()
#     text = driver_demoqa.locator(text_loc).text_content()
#     assert text == "You have done a double click"

@check_time
def test(driver_demoqa):
    driver_demoqa.goto(
        url="/buttons",
        wait_until="commit"
    )

    button_loc = "button[id='rightClickBtn']"
    text_loc = "p[id='rightClickMessage']"

    driver_demoqa.locator(button_loc).click(button='right')
    text = driver_demoqa.locator(text_loc).text_content()
    assert text == "You have done a right click"