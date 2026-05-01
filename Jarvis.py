import os
import sys
import json
import subprocess
import time

CONFIG_FILE = "config.json"

def clear():
    os.system('clear')

# --- 1. AUTO SETUP FEATURE ---
def auto_setup():
    clear()
    print(" [!] Starting Auto-Setup... Please wait.\n")
    commands = [
        "pkg update -y",
        "pkg upgrade -y",
        "pkg install termux-api -y",
        "pkg install python -y",
        "pip install requests"
    ]
    for cmd in commands:
        print(f"[*] Executing: {cmd}")
        os.system(cmd)
    
    print("\n [✓] All requirements installed successfully!")
    time.sleep(2)

# --- 2. CONFIGURATION MANAGER ---
def load_config():
    if not os.path.exists(CONFIG_FILE):
        return {"name": "Jarvis", "api_key": "", "model": "openrouter/auto"}
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)
    print("\n [✓] Settings Saved!")
    time.sleep(1)

# --- 3. SETTINGS / API SETUP ---
def setup_menu():
    while True:
        clear()
        config = load_config()
        print("===== JARVIS SETUP MENU =====")
        print(f"1. Set API Key   (Status: {'Set' if config['api_key'] else 'Empty'})")
        print(f"2. Set Model     (Current: {config['model']})")
        print(f"3. Change Name   (Current: {config['name']})")
        print("4. Back to Main Menu")
        
        choice = input("\nSelect Option: ")
        
        if choice == '1':
            config['api_key'] = input("Enter OpenRouter API Key: ")
            save_config(config)
        elif choice == '2':
            print("\nExamples: google/gemini-pro-1.5, meta-llama/llama-3-8b")
            config['model'] = input("Enter Model Path: ")
            save_config(config)
        elif choice == '3':
            config['name'] = input("Enter Jarvis New Name: ")
            save_config(config)
        elif choice == '4':
            break

# --- 4. START JARVIS (The Engine) ---
def start_jarvis():
    config = load_config()
    if not config['api_key']:
        print("\n [!] Error: API Key nahi mili! Pehle Setup mein jayein.")
        time.sleep(2)
        return

    clear()
    os.system(f"termux-tts-speak 'System Online. Hello Sir, {config['name']} is ready.'")
    print(f"--- {config['name']} Is Now Active ---")
    
    while True:
        query = input(f"\n{config['name']} > ").lower()
        
        if "exit" in query or "quit" in query:
            os.system("termux-tts-speak 'System shutdown'")
            break
        
        # Flashlight Command
        elif "light on" in query:
            os.system("termux-flashlight on")
            print("[*] Flashlight On")
            
        elif "light off" in query:
            os.system("termux-flashlight off")
            print("[*] Flashlight Off")

        # Battery Command
        elif "battery" in query:
            res = os.popen("termux-battery-status").read()
            bat = json.loads(res)['percentage']
            os.system(f"termux-tts-speak 'Sir, battery is at {bat} percent'")
            print(f"Battery: {bat}%")

        else:
            print("Processing via OpenRouter...")
            # Yahan baad mein hum API request ka function call karenge.

# --- MAIN DASHBOARD ---
def main_dashboard():
    while True:
        clear()
        print("==============================")
        print("   JARVIS TERMUX DASHBOARD   ")
        print("==============================")
        print("1. START JARVIS")
        print("2. SETUP JARVIS (API/Model)")
        print("3. AUTO-SETUP (Install All)")
        print("4. EXIT")
        print("==============================")
        
        choice = input("\nChoose an option (1-4): ")
        
        if choice == '1':
            start_jarvis()
        elif choice == '2':
            setup_menu()
        elif choice == '3':
            auto_setup()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid Option!")
            time.sleep(1)

if __name__ == "__main__":
    main_dashboard()
