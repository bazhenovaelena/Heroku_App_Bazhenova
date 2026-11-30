from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path

def test_context_menu(driver):
    driver.get('https://the-internet.herokuapp.com/context_menu')
    actions = ActionChains(driver)
    hotspot = driver.find_element(By.XPATH, '//div[@id="hot-spot"]')
    actions.move_to_element(hotspot)\
           .context_click(hotspot).perform()
    alert = driver.switch_to.alert
    assert alert.text == 'You selected a context menu'
    alert.accept()

def  test_dynamic_controls(driver):
    driver.get('https://the-internet.herokuapp.com/dynamic_controls')
    remove_button = driver.find_element(By.XPATH, '//button[text()="Remove"]')
    remove_button.click()
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located((By.XPATH, '//p[contains(text(), "gone")]')))
    wait.until(EC.invisibility_of_element_located((By.XPATH, '//input[@type="checkbox"]')))
    input_field = driver.find_element(By.XPATH, '//input[@type="text"]')
    assert input_field.is_enabled() is False
    enable_button = driver.find_element(By.XPATH, '//button[text()="Enable"]')
    enable_button.click()
    wait.until(EC.visibility_of_element_located((By.XPATH, '//p[contains(text(), "enabled")]')))
    assert input_field.is_enabled() is True

def test_file_upload(driver):
    driver.get('https://the-internet.herokuapp.com/upload')
    file_path = Path("C:/Users/Mi/Desktop/Heroku_App_Bazhenova/homework_3_advanced/file.txt").resolve()
    driver.find_element(By.ID, "file-upload").send_keys(str(file_path))
    driver.find_element(By.ID, "file-submit").click()
    uploaded_file = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'uploaded-files')))
    assert uploaded_file.text == "file.txt"

def test_frames(driver):
    driver.get('https://the-internet.herokuapp.com/frames')
    driver.find_element(By.LINK_TEXT, "iFrame").click()
    iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "mce_0_ifr")))
    driver.switch_to.frame(iframe)
    text = driver.find_element(By.XPATH, '//p[contains(text(), "content")]')
    assert text.text == "Your content goes here."
    driver.switch_to.default_content()








