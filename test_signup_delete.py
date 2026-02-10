import asyncio
from playwright.async_api import async_playwright
import datetime
async def main():
# PURPOSE: Signup -> Create account -> Delete account on automationexercise.com
    page = None
    browser = None
    try:
        async  with  async_playwright() as p:
            # launch a chromium browser and wait for the site to loaded 
            browser = await p.chromium.launch(headless=False)
            context= await browser.new_context()
            page= await context.new_page() 
            await page.goto('http://automationexercise.com')
            await page.wait_for_load_state('networkidle')
            await signup(page)
            await fill_account_info(page)
            await delete_account(page)
            await context.close()
            await browser.close()

    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        # Take screenshot on failure
        if page:
            await page.screenshot(path="test_case_failure.png")
            print("📸 Screenshot saved as 'test_case_failure.png'")
        raise

async def signup(page):
    #initiating the signing up process with 
    await page.get_by_text('Signup / Login').click()
    await page.get_by_text("New User Signup!").wait_for(state="visible")
    username = input("Please enter Your Name: ")
    email =input ("Please enter your Email: ")
    print("Signing up with Name: "+ username + " and Email: "+ email +" ...")
    await page.locator('[data-qa="signup-name"]').fill(username)
    await page.locator('[data-qa="signup-email"]').fill(email)
    await page.get_by_role("button",name ="Signup").click()
    await page.wait_for_timeout(1000)

async def fill_account_info(page):
    await page.get_by_text("ENTER ACCOUNT INFORMATION").wait_for(state="visible")
    print("Filling User Information.")
    test_user= input("type 'default' for test user info, press enter to fill user info by yourself: ")
    # Fill user info with simple defaults 
    if test_user.lower() == "default":
        await page.fill('#password',"password")
        await page.locator('[id="first_name"]').fill("Test")
        await page.locator('[id="last_name"]').fill("user")
        await page.select_option('#days', "10")
        await page.select_option('#months',"10")
        await page.select_option('#years', "2000")
        await page.check('#newsletter')
        await page.check('#optin')
        await page.fill('[id="company"]', "ACME Ltd")
        await page.fill('[id="address1"]', "123 Automation St")
        await page.select_option("#country", "United States")
        await page.fill('[id="state"]', "CA")
        await page.fill('[id="city"]', "San Francisco")
        await page.fill('[id="zipcode"]', "94107")
        await page.fill('[id="mobile_number"]', "+1234567890")
        await page.wait_for_timeout(2000)
        await page.locator('[data-qa="create-account"]').click()
        await page.get_by_text("Account Created!").wait_for(state="visible")
        print("✅ Account Created!")   
        await page.wait_for_timeout(2000)
        return        
    # Fill all the attributes bulk by bulk
    while True:
        title = input("Choose 1 for Mr. or 2 for Mrs.: ")

        if title == "1":
            await page.check('#id_gender1')
            break
        elif title == "2":
            await page.check('#id_gender2')
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
    password = input("Please enter your password: ")
    await page.fill('#password',password)
    
    while True:
        try:
            date_input = input("Enter date (YYYY-MM-DD): ")
            date_obj = datetime.strptime(date_input, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Try again.")
    await page.select_option('#days', str(date_obj.day))
    await page.select_option('#months', str(date_obj.month))
    await page.select_option('#years', str(date_obj.year))
    await page.check('#newsletter')
    await page.check('#optin')
    fname= input("Please enter your First name: ")
    lname= input("Please enter your Last name: ")
    cname= input("Please enter your company name if exist: ")
    await page.locator('[id="first_name"]').fill(fname)
    await page.locator('[id="last_name"]').fill(lname)
    await page.locator('[id="company"]').fill(cname)
    address = input("Please enter your Address (Street address, P.O. Box, Company name, etc.): ")
    await page.locator('[id="address1"]').fill(address)
    address2 = input("Please enter another Address if valid or 'not valid': ")
    if address2 != "not valid":
        await page.locator('[id="address2"]').fill(address2)
    country = input("please pick your country from these options: India, United States, Canada, Australia, New Zealand, Singapore: ")
    await page.select_option('#country', country)
    state =input("Please enter your State:")
    city =input("Please enter your City:")
    zipcode =input("Please enter your Zipcode:")
    Number =input("Please enter your Number:")
    await page.locator('[id="state"]').fill(state)
    await page.locator('[id="city"]').fill(city)
    await page.locator('[id="zipcode"]').fill(zipcode)
    await page.locator('[id="mobile_number"]').fill(Number)
    await page.locator('[data-qa="create-account"]').click()
    await page.get_by_text("Account Created!").wait_for(state="visible")
    print("✅ Account Created!")
    await page.wait_for_timeout(2000)

async def delete_account(page):
    # Verify deleting prosses 
    print("Let's delete it.")
    await page.locator('[data-qa="continue-button"]').click()
    await page.get_by_text("Delete Account").wait_for(state="visible")
    await page.locator('[href="/delete_account"]').click()
    await page.get_by_text("ACCOUNT DELETED!").wait_for(state="visible")
    print("✅ ACCOUNT DELETED!")
    await page.wait_for_timeout(5000)
    


asyncio.run(main())