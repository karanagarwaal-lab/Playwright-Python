from playwright.sync_api import playwright

def test_get_api(playwright: playwright):
    request = playwright.request.new_context()
    response = request.get("https://gorest.co.in/public/v3/users")

    assert response.status == 200
    json_data = response.json()
    print(json_data)
    # assert json_data["id"] == 1

    request.dispose()
    print("this test complete successfully")

