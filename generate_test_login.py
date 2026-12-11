def generate_test_cases(requirement: str):

test_cases: list[dict] = [
{
"test_case_id": "TC_001",
"scenario": "Verify valid login",
"expected_result": "User should login successfully"
},
{
"test_case_id": "TC_002",
"scenario": "Verify invalid password",
"expected_result": "Error message should be displayed"
},
{
"test_case_id": "TC_003",
"scenario": "Verify empty username",
"expected_result": "Username validation message should appear"
}
]

print("Requirement:", requirement)
print("\nGenerated Test Cases:")

for test in test_cases:
print("\nTest Case ID:", test["test_case_id"])
print("Scenario:", test["scenario"])
print("Expected Result:", test["expected_result"])


requirement = "User should be able to login with email and password"

generate_test_cases(requirement)

#  git init
#  git status
#  git add filename or git add . 
#  git commit -m "first commit"
#  git log
#  git branch -M main
#  git branch
#  git remote add origin "github repo url"
#  git push -u origin main 