#!/usr/bin/env python3
from datetime import datetime
from typing import Set, Dict, List
import json
import os

class WhatsAppBanBot:
    def __init__(self, data_file="banned_numbers.json"):
        self.data_file = data_file
        self.banned_numbers: Set[str] = set()
        self.ban_log: List[Dict] = []
        self.load_data()
    
    def load_data(self):
        """Load ban list from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.banned_numbers = set(data.get('banned_numbers', []))
                    self.ban_log = data.get('ban_log', [])
                print("✓ Data loaded from file")
            except Exception as e:
                print(f"✗ Error loading data: {e}")
        else:
            print("✓ Starting with empty ban list")
    
    def save_data(self):
        """Save ban list to file"""
        try:
            data = {
                'banned_numbers': list(self.banned_numbers),
                'ban_log': self.ban_log
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
            print("✓ Data saved successfully")
        except Exception as e:
            print(f"✗ Error saving data: {e}")
    
    def ban_number(self, phone_number: str, reason: str = "Test ban") -> bool:
        """Ban a number"""
        if phone_number in self.banned_numbers:
            print(f"✗ {phone_number} is already banned")
            return False
        
        self.banned_numbers.add(phone_number)
        self.ban_log.append({
            "number": phone_number,
            "reason": reason,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        self.save_data()
        print(f"✓ {phone_number} has been banned - Reason: {reason}")
        return True
    
    def unban_number(self, phone_number: str) -> bool:
        """Unban a number"""
        if phone_number not in self.banned_numbers:
            print(f"✗ {phone_number} is not banned")
            return False
        
        self.banned_numbers.remove(phone_number)
        self.save_data()
        print(f"✓ {phone_number} has been unbanned")
        return True
    
    def is_banned(self, phone_number: str) -> bool:
        """Check if number is banned"""
        return phone_number in self.banned_numbers
    
    def get_ban_list(self) -> Set[str]:
        """Get all banned numbers"""
        return self.banned_numbers.copy()
    
    def get_ban_log(self) -> List[Dict]:
        """Get ban history"""
        return self.ban_log.copy()
    
    def display_menu(self):
        """Display interactive menu"""
        while True:
            print("\n" + "="*40)
            print("    WhatsApp Ban Bot - Termux")
            print("="*40)
            print("1. Ban a number")
            print("2. Unban a number")
            print("3. Check if number is banned")
            print("4. View all banned numbers")
            print("5. View ban history")
            print("6. Exit")
            print("="*40)
            
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1":
                number = input("Enter phone number to ban: ").strip()
                reason = input("Enter reason (optional): ").strip() or "Manual ban"
                self.ban_number(number, reason)
            
            elif choice == "2":
                number = input("Enter phone number to unban: ").strip()
                self.unban_number(number)
            
            elif choice == "3":
                number = input("Enter phone number to check: ").strip()
                status = "✓ BANNED" if self.is_banned(number) else "✗ NOT BANNED"
                print(f"{number}: {status}")
            
            elif choice == "4":
                ban_list = self.get_ban_list()
                if ban_list:
                    print("\nBanned Numbers:")
                    for i, num in enumerate(ban_list, 1):
                        print(f"  {i}. {num}")
                else:
                    print("No banned numbers yet")
            
            elif choice == "5":
                log = self.get_ban_log()
                if log:
                    print("\nBan History:")
                    for entry in log:
                        print(f"  - {entry['number']}: {entry['reason']} ({entry['timestamp']})")
                else:
                    print("No ban history yet")
            
            elif choice == "6":
                print("Exiting...")
                break
            
            else:
                print("✗ Invalid choice. Try again.")

if __name__ == "__main__":
    bot = WhatsAppBanBot()
    bot.display_menu()
