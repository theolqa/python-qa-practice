"""
Download and upload
https://demoqa.com/upload-download
"""

def test_link_new_tab1(driver_demoqa):
    driver_demoqa.goto(
        url="upload-download",
        wait_until="domcontentloaded"
    )


