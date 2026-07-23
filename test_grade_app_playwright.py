import os
import sys
import time
import subprocess
import urllib.request
from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

STREAMLIT_URL = "http://localhost:8501"

def is_server_running(url):
    try:
        response = urllib.request.urlopen(url, timeout=2)
        return response.status == 200
    except Exception:
        return False

def ensure_streamlit_running():
    if is_server_running(STREAMLIT_URL):
        print(f"✅ Streamlit app is already running on {STREAMLIT_URL}")
        return None
    
    print("🚀 Starting Streamlit server...")
    venv_streamlit = os.path.join(os.path.dirname(sys.executable), "streamlit")
    app_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grade_app.py")
    
    process = subprocess.Popen(
        [venv_streamlit, "run", app_path, "--server.headless=true", "--server.port=8501"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Wait for server to start
    start_time = time.time()
    while time.time() - start_time < 15:
        if is_server_running(STREAMLIT_URL):
            print(f"✅ Streamlit server started successfully at {STREAMLIT_URL}")
            return process
        time.sleep(1)
        
    print("❌ Streamlit server failed to start within timeout.")
    process.kill()
    sys.exit(1)

def run_automation_tests():
    server_process = ensure_streamlit_running()
    
    print("\n🎭 Running Playwright Automation Tests & Screenshot Capture...")
    
    test_cases = [
        {"name": "Invalid_Score_High", "score": 105.0, "expected_text": "Invalid Grade Entered", "screenshot": "1_invalid_high.png"},
        {"name": "Invalid_Score_Low", "score": -15.0, "expected_text": "Invalid Grade Entered", "screenshot": "2_invalid_low.png"},
        {"name": "Grade_A", "score": 95.0, "expected_text": "Assigned Letter Grade", "grade_symbol": "A", "screenshot": "3_grade_A.png"},
        {"name": "Grade_B", "score": 85.0, "expected_text": "Assigned Letter Grade", "grade_symbol": "B", "screenshot": "4_grade_B.png"},
        {"name": "Grade_C", "score": 75.0, "expected_text": "Assigned Letter Grade", "grade_symbol": "C", "screenshot": "5_grade_C.png"},
        {"name": "Grade_D", "score": 65.0, "expected_text": "Assigned Letter Grade", "grade_symbol": "D", "screenshot": "6_grade_D.png"},
        {"name": "Grade_F", "score": 45.0, "expected_text": "Assigned Letter Grade", "grade_symbol": "F", "screenshot": "7_grade_F.png"},
    ]
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 900})
            page = context.new_page()
            
            print(f"🌐 Navigating to {STREAMLIT_URL}...")
            page.goto(STREAMLIT_URL, wait_until="networkidle")
            page.wait_for_selector("div.stApp", timeout=10000)
            
            for index, tc in enumerate(test_cases, 1):
                print(f"\n🧪 Testcase [{index}/{len(test_cases)}]: {tc['name']} (Score: {tc['score']})")
                
                # Locate Streamlit number input
                number_input = page.locator("input[type='number']").first
                number_input.wait_for(state="visible", timeout=5000)
                
                # Clear and type score
                number_input.fill(str(tc["score"]))
                
                # Click Submit / Calculate button
                submit_button = page.locator("button:has-text('Calculate Grade'), button:has-text('Submit')").first
                submit_button.click()
                
                # Wait briefly for Streamlit re-render
                time.sleep(1.5)
                
                # Take screenshot
                screenshot_path = os.path.join(SCREENSHOTS_DIR, tc["screenshot"])
                page.screenshot(path=screenshot_path, full_page=True)
                print(f"📸 Screenshot saved: {screenshot_path}")
                
                # Assertions
                page_content = page.content()
                assert tc["expected_text"] in page_content, f"Expected '{tc['expected_text']}' in page content"
                if "grade_symbol" in tc:
                    # Verify grade symbol is present
                    grade_badge = page.locator(".grade-badge")
                    if grade_badge.count() > 0:
                        badge_text = grade_badge.inner_text().strip()
                        assert badge_text == tc["grade_symbol"], f"Expected grade badge '{tc['grade_symbol']}', got '{badge_text}'"
                        print(f"✅ Verified Grade Badge: {badge_text}")
                
                print(f"✅ Test PASSED: {tc['name']}")
                
            browser.close()
            print("\n🎉 All Playwright automated tests completed successfully!")
            
    finally:
        if server_process:
            print("🧹 Cleaning up background Streamlit server...")
            server_process.terminate()

if __name__ == "__main__":
    run_automation_tests()
