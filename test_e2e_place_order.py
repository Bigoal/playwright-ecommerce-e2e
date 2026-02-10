import asyncio
from playwright.async_api import async_playwright
import random

async def main():
    page = None
    browser = None
    try:
        async  with  async_playwright() as p:
            browser= await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()
            await page.goto("http://automationexercise.com/")
            while(True):
                await page.wait_for_load_state("networkidle")
                select = input("1 -> Login 2 -> Add to chart 3-> Show total price 4 -> Place order 5 -> Exit \nChoose: ")
                if select =="1" :await login(page)
                if select =="2" :await add_to_cart(page)
                if select =="3" :await Show_Total_price(page)
                if select =="4" :await place_order(page)
                if select =="5" :
                    print("Thank you.")
                    break
            await context.close()
            await browser.close()
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        # Take screenshot on failure
        if page:
            await page.screenshot(path="test_case_failure.png")
            print("📸 Screenshot saved as 'test_case_failure.png'")
        raise   
    
async def login(page):
    await page.get_by_text("Signup / Login").click()
    await close_modal_if_present(page)
    email= None
    password=None
    while(True):
        select = input("1 -> Manual login credentials\n2 -> Test user built-in credentials\nChoose: ").strip()
        if select == "1":
            email= input("Please enter your email: ")
            password= input("Please enter your password: ")
            break
        if select== "2":
            email= "1Test@user.com"
            password ="test"
            break
        print("Invalid choice. Please enter 1 or 2.")
    await page.locator('[data-qa="login-email"]').fill(email)
    await page.locator('[data-qa="login-password"]').fill(password)
    await page.get_by_role("button", name = "Login").click()
    await close_modal_if_present(page)
    await page.wait_for_load_state("networkidle")
    if await page.get_by_text("Your email or password is incorrect!").is_visible():
        print("❌ Your email or password is incorrect!")
        return
    await page.get_by_text("logged in as").wait_for(state="visible")
    print("✅ logged in successfuly!")

        
async def add_to_cart(page):
    await page.wait_for_load_state("networkidle")
    if not await page.get_by_text("Logged in as").is_visible():
        print("Please login first.")
        return    
    await page.get_by_text("Products").first.click()
    await close_modal_if_present(page)
    item=None
    while (True):
        select= input("1 -> Random item \n2 -> Item's name \nChoose:")
        if select == "1":
            items = page.locator(".col-sm-4")
            count =await items.count()
            random_idx= random.randint(0,count-1)
            item=items.nth(random_idx)
            break
        if select == "2":
            item_name=input("Please enter the product's name: ")
            if await page.get_by_text(item_name).first.is_visible():
                item = page.get_by_text(item_name)
                for _ in range(4):  # go up 5 parent levels
                    item = item.locator("..")
                break
            print("❌ invalid name")
            return
        print("Please enter valid number.")
    item_name= await item.locator("p").first.inner_text()
    await item.locator('[class="btn btn-default add-to-cart"]').first.click()
    await page.locator('[class="btn btn-success close-modal btn-block"]').click()
    print("✅ "+ item_name + " added to cart successfully!")
    return
async def Show_Total_price(page):
    await page.wait_for_load_state("networkidle")
    if not await page.get_by_text("Logged in as").is_visible():
        print("Please login first.")
        return
    await page.locator('[href="/view_cart"]').first.click()
    await close_modal_if_present(page)
    if await page.get_by_text("Cart is empty!").is_visible():
        print("Cart is empty!")
        return
    await page.get_by_text("Proceed To Checkout").click()
    await close_modal_if_present(page)
    total_price= await page.locator(".cart_total_price").last.inner_text()
    print("Total price: "+ total_price)
async def place_order(page):
    if not await page.get_by_text("Logged in as").is_visible():
        print("Please login first.")
        return
    await page.locator('[href="/view_cart"]').first.click()
    await close_modal_if_present(page)
    if await page.get_by_text("Cart is empty!").is_visible():
        print("Cart is empty!")
        return
    await page.get_by_text("Proceed To Checkout").click()
    await close_modal_if_present(page)
    await page.get_by_text("Place Order").click()
    await close_modal_if_present(page)
    while(True):
        select = input("1 -> Fill the payment \n2 -> Built in form \nChoose: ")
        if select == "1":
            name= input("Name on card: ")
            card_number=input("Card number: ")
            cvc= input("CVC: ")
            ex_mon= input("Expiration month: ")
            ex_year= input("Expiration year: ")
            await page.fill("input[data-qa='name-on-card']", name)
            await page.fill("input[data-qa='card-number']", card_number)
            await page.fill("input[data-qa='cvc']", cvc)
            await page.locator("input[name='expiry_month']").fill(ex_mon)
            await page.locator("input[name='expiry_year']").fill(ex_year)
            break
        if select == "2":
            name = "Test name"
            card_number ="1111222233334444"
            cvc = "123"
            ex_mon="10"
            ex_year = "2030"
            await page.fill("input[data-qa='name-on-card']", name)
            await page.fill("input[data-qa='card-number']", card_number)
            await page.fill("input[data-qa='cvc']", cvc)
            await page.locator("input[name='expiry_month']").fill(ex_mon)
            await page.locator("input[name='expiry_year']").fill(ex_year)
            break
        print("Please enter valid number.")
    await page.get_by_text("Pay and Confirm Order").click()
    await close_modal_if_present(page)
    await page.get_by_text("Order Placed!").wait_for(state="visible")
    print("✅ Order placed Successfully")                           
async def close_modal_if_present(page):
    close_selectors = [
        "button.close",
        "text=Close",
        "text=close",
        ".modal .close",
        ".btn-success.close-modal",
    ]
    for sel in close_selectors:
        loc = page.locator(sel)
        if await loc.count() > 0 and await loc.first.is_visible():
            try:
                await loc.first.click()
            except Exception:
                pass 

asyncio.run(main())