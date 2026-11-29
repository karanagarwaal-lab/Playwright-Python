from playwright.sync_api import Page, expect

def test_download_file(page: Page):
    page.goto("https://practice-automation.com/download/download-file/")
    page.wait_for_timeout(3000)

    download_link = page.locator(
        ".wpdm-download-link.download-on-click.btn.btn-primary"
    )
    expect(download_link).to_have_text("Download")

    with page.expect_download() as download_info:
        download_link.click()

    download = download_info.value
    assert download.suggested_filename.lower().endswith(".pdf")