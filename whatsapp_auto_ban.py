#!/usr/bin/env python3
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
import os

class WhatsAppAutoBan:
    def __init__(self):
        self.driver = None
        self.banned_log = "real_ban_log.json"
        self.load_log()
    
    def load_log(self):
        if os.path.exists(self.banned_log):
            with open(self.banned_log, 'r') as f:
                self.log = json.load(f)
        else:
            self.log = {"banned": []}
    
    def save_log(self):
        with open(self.banned_log, 'w') as f:
            json.dump(self.log, f, indent=2)
    
    def start_whatsapp_web(self):
        print("Starting WhatsApp Web...")
        options = webdriver.ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        self.driver = webdriver.Chrome(options=options)
        self.driver.get("https://web.whatsapp.com")
        
        print("Waiting for QR code scan...")
        time.sleep(20)
        print("Logged in successfully!")
    
    def search_contact(self, phone_number):
        try:
            search_box = self.driver.find_element(By.XPATH, "//input[@title='Search input textbox']")
            search_box.clear()
            search_box.send_keys(phone_number)
            time.sleep(2)
            
            contact = self.driver.find_element(By.XPATH, "//div[contains(@class, 'chat')]")
            contact.click()
            time.sleep(1)
            print(f"Found contact: {phone_number}")
            return True
        except Exception as e:
            print(f"Could not find contact: {e}")
            return False
    
    def report_contact(self, phone_number, reason="Spam"):
        try:
            menu_button = self.driver.find_element(By.XPATH, "//button[@aria-label='Menu']")
            menu_button.click()
            time.sleep(1)
            
            report_option = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Report')]"))
            )
            report_option.click()
            time.sleep(1)
            
            print(f"Reported {phone_number}")
            
            self.log["banned"].append({
                "number": phone_number,
                "reason": reason,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            })
            self.save_log()
            
            return True
        except Exception as e:
            print(f"Error reporting contact: {e}")
            return False
    
    def block_contact(self, phone_number):
        try:
            menu_button = self.driver.find_element(By.XPATH, "//button[@aria-label='Menu']")
            menu_button.click()
            time.sleep(1)
            
            block_option = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Block')]"))
            )
            block_option.click()
            time.sleep(1)
            
            print(f"Blocked {phone_number}")
            return True
        except Exception as e:
            print(f"Error blocking contact: {e}")
            return False
    
    def ban_number(self, phone_number, reason="Spam"):
        if self.search_contact(phone_number):
            self.report_contact(phone_number, reason)
            self.block_contact(phone_number)
            print(f"BANNED: {phone_number}\n")
            return True
        return False
    
    def close(self):
        self.driver.quit()
    
    def interactive_mode(self):
        self.start_whatsapp_web()
        
        while True:
            print("\n" + "="*50)
            print("1. Ban a number")
            print("2. View banned numbers")
            print("3. Exit")
            print("="*50)
            
            choice = input("Enter choice (1-3): ").strip()
            
            if choice == "1":
                number = input("Enter phone number (with country code): ").strip()
                reason = input("Reason for ban: ").strip() or "Spam"
                self.ban_number(number, reason)
            
            elif choice == "2":
                print("\nBanned Numbers:")
                for item in self.log["banned"]:
                    print(f"  - {item['number']}: {item['reason']} ({item['timestamp']})")
            
            elif choice == "3":
                print("Closing...")
                self.close()
                break
            
            else:
                print("Invalid choice")

if __name__ == "__main__":
    bot = WhatsAppAutoBan()
    bot.interactive_mode()
