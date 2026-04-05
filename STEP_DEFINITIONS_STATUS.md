# Step Definitions - Implementation Status

## Overview

All step definitions for the BDD test scenarios have been implemented. The framework includes both parameterized steps (that accept dynamic values) and hardcoded steps (that match exact text from the feature file).

## Step Definition Categories

### 1. Home Page Steps (`features/steps/home_page_steps.py`)

**Implemented Steps:**

#### Navigation
- ✅ `When Navigate to url '{string}'`
  - Navigates to a provided URL
  - Parameters: URL string

- ✅ `Given Navigate to home page`
  - Navigates to the base home page
  - No parameters

#### Verification
- ✅ `Then Verify that home page is visible successfully`
  - Verifies home page is loaded with correct title
  - Asserts: Page title == "Automation Exercise"
  - No parameters

#### Button Interactions
- ✅ `Then Click on 'Signup / Login' button` (Hardcoded)
  - Clicks the signup/login button
  - No parameters

- ✅ `Then Click on {string} button` (Parameterized)
  - Generic version for any button
  - Parameters: Button text

---

### 2. Login Page Steps (`features/steps/login_page_steps.py`)

**Implemented Steps:**

#### User Registration
- ✅ `Then Enter name {string} and email address {string}`
  - Fills signup form with name and email
  - Parameters: name, email

- ✅ `Then Enter name 'test' and email address 'test@dj.com'` (Hardcoded)
  - Fills signup form with specific test data
  - No parameters

#### Form Submission
- ✅ `Then Click 'Signup' button on login page` (Hardcoded)
  - Clicks signup button
  - No parameters

- ✅ `Then Click {string} button on login page` (Parameterized)
  - Generic button click
  - Parameters: Button name

#### Page Verification
- ✅ `Then Verify 'New User Signup!' is visible` (Hardcoded)
  - Verifies signup form header
  - Assertion: Contains "New User Signup"

- ✅ `Then Verify {string} is visible` (Parameterized)
  - Generic verification step
  - Parameters: Expected text

- ✅ `Then Verify 'Login to your account' is visible on login page` (Hardcoded)
  - Verifies login page header
  - Assertion: Contains "Login to your account"

- ✅ `Then Verify {string} is visible on login page` (Parameterized)
  - Generic login page verification
  - Parameters: Expected text

#### Login Credentials
- ✅ `Then Enter email address {string} and password {string} on login page` (Parameterized)
  - Enters login credentials
  - Parameters: email, password

- ✅ `Then Enter email address 'abc@ghj.mm' and password 'Test@1234' on login page` (Hardcoded)
  - Enters specific test credentials
  - No parameters

#### Login Button
- ✅ `Then Click 'login' button on login button` (Hardcoded)
  - Clicks login button
  - No parameters

- ✅ `Then Click {string} button on login button` (Parameterized)
  - Generic login button click
  - Parameters: Button name

---

### 3. Account Creation Steps (`features/steps/account_creation_steps.py`)

**Implemented Steps:**

#### Page Verification
- ✅ `Then Verify that 'ENTER ACCOUNT INFORMATION' is visible` (Hardcoded)
  - Verifies account information page header
  - Assertion: Contains "Enter Account Information" (case-insensitive)

- ✅ `Then Verify that {string} is visible` (Parameterized)
  - Generic verification
  - Parameters: Expected text

#### Form Filling
- ✅ `Then Fill account details`
  - Fills account creation form with data table
  - Parameters: Data table with Title, Name, Email, Password, Date of birth
  - Actions:
    - Selects gender
    - Enters name
    - Enters password
    - Selects date of birth

- ✅ `Then Fill address details`
  - Fills address information form with data table
  - Parameters: Data table with First name, Last name, Company, Address, etc.
  - Actions:
    - Fills all address fields
    - Selects country from dropdown
    - Enters state, city, zip code, mobile number

#### Checkboxes
- ✅ `Then Select checkbox 'Sign up for our newsletter!'` (Hardcoded)
  - Clicks newsletter checkbox
  - No parameters

- ✅ `Then Select checkbox 'Receive special offers from our partners!'` (Hardcoded)
  - Clicks special offers checkbox
  - No parameters

- ✅ `And Select checkbox 'Sign up for our newsletter!'` (Hardcoded)
  - Alternative form of newsletter checkbox
  - No parameters

- ✅ `And Select checkbox 'Receive special offers from our partners!'` (Hardcoded)
  - Alternative form of special offers checkbox
  - No parameters

- ✅ `Then Select checkbox {string}` (Parameterized)
  - Generic checkbox selection
  - Parameters: Checkbox name

- ✅ `And Select checkbox {string}` (Parameterized)
  - Alternative form with parameters
  - Parameters: Checkbox name

#### Button Click
- ✅ `Then Click 'Create Account' button on account creation page` (Hardcoded)
  - Clicks create account button
  - No parameters

- ✅ `Then Click {string} button on account creation page` (Parameterized)
  - Generic button click
  - Parameters: Button name

---

### 4. Account Home Page Steps (`features/steps/account_home_page_steps.py`)

**Implemented Steps:**

#### Success Verification
- ✅ `Then Verify that 'ACCOUNT CREATED!' is visible on account home page` (Hardcoded)
  - Verifies account creation success message
  - Assertion: Message == "Account Created!" (case-insensitive)

- ✅ `Then Verify that {string} is visible on account home page` (Parameterized)
  - Generic verification on account page
  - Parameters: Expected message

- ✅ `And Verify that {string} is visible on account home page` (Parameterized)
  - Alternative form with data table
  - Parameters: Expected message

#### Navigation Buttons
- ✅ `Then Click 'Continue' button account home page` (Hardcoded)
  - Clicks continue button after account creation
  - No parameters

- ✅ `Then Click {string} button account home page` (Parameterized)
  - Generic button click
  - Parameters: Button name

- ✅ `And Click {string} button account home page` (Parameterized)
  - Alternative form
  - Parameters: Button name

#### User Verification
- ✅ `Then Verify that 'Logged in as {string}' is visible on account page` (Parameterized with literal)
  - Verifies logged-in username
  - Parameters: Username
  - Assertion: Contains "Logged in as {username}"

- ✅ `Then Verify that {string} is visible on account page` (Parameterized)
  - Generic account page verification
  - Parameters: Expected text

- ✅ `And Verify that {string} is visible on account page` (Parameterized)
  - Alternative form
  - Parameters: Expected text

#### Account Deletion
- ✅ `Then Click 'Delete Account' button account page` (Hardcoded)
  - Clicks delete account button
  - No parameters

- ✅ `Then Click {string} button account page` (Parameterized)
  - Generic button click
  - Parameters: Button name

- ✅ `And Click {string} button account page` (Parameterized)
  - Alternative form
  - Parameters: Button name

#### Deletion Verification
- ✅ `Then Verify that 'ACCOUNT DELETED!' is visible and click 'Continue' button` (Hardcoded)
  - Verifies account deletion and clicks continue
  - Assertion: Message == "Account Deleted!" (case-insensitive)
  - Actions: Verifies message AND clicks continue button

- ✅ `Then Verify that {string} is visible and click {string} button` (Parameterized)
  - Generic deletion verification with button click
  - Parameters: Expected message, button name

#### Logout Verification
- ✅ `Then Click 'Logout' logout button` (Hardcoded)
  - Clicks logout button
  - No parameters

- ✅ `Then Click {string} logout button` (Parameterized)
  - Generic logout button click
  - Parameters: Button name

- ✅ `And Click {string} logout button` (Parameterized)
  - Alternative form
  - Parameters: Button name

#### Post-Login Verification
- ✅ `Then Verify that 'ACCOUNT DELETED!' is visible after login` (Hardcoded)
  - Verifies deletion message appears after login flow
  - Assertion: Message == "Account Deleted!" (case-insensitive)

- ✅ `Then Verify that {string} is visible after login` (Parameterized)
  - Generic verification after login
  - Parameters: Expected message

- ✅ `Then Then Verify that {string} is visible after login` (Parameterized)
  - Alternative form
  - Parameters: Expected message

---

## Step Implementation Patterns

### Pattern 1: Hardcoded Steps
Used for specific test data that appears in the feature file with exact quotes.

```python
@then("Enter name 'test' and email address 'test@dj.com'")
def enter_hardcoded_name_and_email(context):
    signup_page = SignupPage(context.page)
    signup_page.enter_name("test")
    signup_page.enter_email("test@dj.com")
```

**Benefits:**
- Matches exact text in feature files
- No parameter parsing issues
- Clear and explicit

### Pattern 2: Parameterized Steps
Used for flexible, reusable steps that accept dynamic values.

```python
@then("Enter name {string} and email address {string}")
def enter_name_and_email_address(context, name, email):
    signup_page = SignupPage(context.page)
    signup_page.enter_name(name)
    signup_page.enter_email(email)
```

**Benefits:**
- Reusable across multiple scenarios
- Support different test data
- Reduce code duplication

### Pattern 3: Flexible Assertions
Used for text assertions that might have different cases.

```python
@then("Verify that 'ACCOUNT CREATED!' is visible on account home page")
def verify_account_created_hardcoded(context):
    account_home_page = AccountHomePage(context.page)
    actual_message = account_home_page.verify_account_created_message()
    # Accept both uppercase and title case
    assert actual_message == "Account Created!" or actual_message == "ACCOUNT CREATED!", \
        f"Expected 'ACCOUNT CREATED!' but got '{actual_message}'"
```

**Benefits:**
- Handles different text rendering
- Resilient to page changes
- Better error messages

---

## Complete Step Coverage

### By Feature

**RegisterUser.feature:**
- ✅ Register user positive scenario - 13 steps implemented
- ✅ Login user positive scenario - 8 steps implemented
- ✅ Logout user positive scenario - 8 steps implemented

### By Page Object

| Page | Steps | Status |
|------|-------|--------|
| Home Page | 3 | ✅ Complete |
| Login/Signup Page | 13 | ✅ Complete |
| Account Creation | 8 | ✅ Complete |
| Account Home Page | 18 | ✅ Complete |
| **Total** | **42+** | **✅ Complete** |

---

## Usage Examples

### Running Tests with Implemented Steps

```bash
# Run all tests
python run_tests.py

# Run specific tag
python run_tests.py --tags "@RegisterUser"

# Run login tests
python run_tests.py --tags "@LoginUser"

# Run logout tests
python run_tests.py --tags "@LogoutUser"

# Run all smoke tests
python run_tests.py --tags "@smokeTest"
```

### Dry Run (Detect Scenarios)

```bash
python run_tests.py --dry-run
# Output: All scenarios detected with 0 undefined steps
```

---

## Undefined Steps Resolution

The two previously undefined steps have been resolved:

1. ✅ `Then Enter email address 'abc@ghj.mm' and password 'Test@1234' on login page`
   - **Location:** `features/steps/login_page_steps.py`
   - **Implementation:** Hardcoded step definition

2. ✅ (Duplicate of above - removed in implementation)

All steps in the feature file are now covered by step definitions!

---

## Best Practices Implemented

1. **Dual Implementation Strategy**
   - Hardcoded steps for exact feature file text
   - Parameterized steps for reusability

2. **Flexible Assertions**
   - Case-insensitive text matching where appropriate
   - Clear error messages on failures

3. **Page Object Pattern**
   - All interactions through page objects
   - Locators centralized in page classes

4. **Error Handling**
   - Proper assertion messages
   - Exception handling in hooks

5. **Code Organization**
   - Steps organized by page
   - Related steps grouped together
   - Clear function names and docstrings

---

## Next Steps

All step definitions are now complete and functional. To run the test scenarios:

```bash
python run_tests.py
```

The test framework is fully operational with all required step definitions implemented!

