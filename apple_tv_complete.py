#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Apple TV Complete Keyboard Control Program
Apple TV 完整鍵盤控制程式

Includes all button functions: arrow keys, Select, Play, Menu, etc.
包含所有按鈕功能：方向鍵、Select、Play、Menu 等
"""

import time
import broadlink
import threading
from pynput import keyboard

# Apple TV Control Codes (using verified working codes)
# Apple TV 控制碼（使用已驗證有效的控制碼）
APPLE_TV_CODES = {
    "up":    "260058000001289312131336143514361411143514351535143514351535141112131311141115351411133613111535141114111212151015351411131212121411151014111411140005960001294814000C570001284812000D05",
    "down":  "260058000001289313121336143515351411133615351435143514361435141112121511141113361411121214361435141114111212151114351411121312121511141112121411140005970001284814000C570001284812000D05",
    "left":  "260050000001289314111435143614351411123812371237123812371237131214111411141112371238121214111435131213121411141112371213131214111411121214111411120005990001284914000D05",
    "right": "260050000001289412121435143614351411143614351336143614351435141113121411141114351411123812371212141115111212141114351411131214111411141112121411140005970001284814000D05",
    "ok":    "260098000001299C1114113A113A113910151239103A1238113B103A11391115101512131114123912131115113A103A1139121411391114123910161015111411151114111410151100055000012A9B12141139113A1139111412391239103A103B1139103A1214121311141115113A103A1114103B11141213111512131213113A10161114111412131214111410151200054F0001294B11000D05",
    "menu":  "260058000001299214111237133712371212143614351436143514351436141114111411121214361435143514111411131214111411121214361411141114111212141114111312140005960001284A12000C570001294814000D05",
    "home":  "2600A8000001299313111534153514351411153514351435153514351435151113111411141113361436123712121510141115111311141114351510131213121312121214111510150005960001284914000C550001294814000C550001294912000C560001284A14000C550001294814000C550001294814000C550001294913000C560001294814000C550001294815000C550001284912000C570001294812000C580001284814000D05",
    "play":  "260098000001289C131313371338123912131238123813381337133812391213121312141213133713381338123812391238131213381213133812131214121312131213131312131300054E0001299C121412381238133813121338123912381238133813371312131312141213123812391213123813131312131312131214123812131214121312131312131313121300054F0001284B12000D05"
}


# Number key mappings
# 數字鍵對應
KEY_MAPPINGS = {
    # Arrow keys / 方向鍵
    keyboard.Key.up: ("up", "上"),
    keyboard.Key.down: ("down", "下"),
    keyboard.Key.left: ("left", "左"),
    keyboard.Key.right: ("right", "右"),
    
    # Number key functions / 數字鍵功能
    keyboard.KeyCode(char='1'): ("menu", "選單"),
    keyboard.KeyCode(char='2'): ("ok", "確認"),
    keyboard.KeyCode(char='4'): ("home", "主畫面"),
    
    # Enter key as confirmation / Enter 鍵作為確認
    keyboard.Key.enter: ("ok", "確認")
}

class AppleTVComplete:
    def __init__(self):
        self.device = None
        self.running = False
        
    def connect(self):
        """Connect to RM Mini 3 / 連接 RM Mini 3"""
        try:
            devices = broadlink.discover(timeout=3, discover_ip_address="192.168.0.24")
            if not devices:
                return False
            self.device = devices[0]
            self.device.auth()
            return True
        except:
            return False
    
    def send(self, command):
        """Send control code / 發送控制碼"""
        if not self.device:
            if not self.connect():
                return False
        try:
            payload = bytes.fromhex(APPLE_TV_CODES[command])
            self.device.send_data(payload)
            return True
        except Exception as e:
            print(f"❌ Send failed / 發送失敗: {e}")
            return False

# Global controller / 全域控制器
controller = AppleTVComplete()

def handle_key(key_info):
    """Handle key press / 處理按鍵"""
    key_display, command = key_info
    print(f"🎮 {key_display} → {command}")
    controller.send(command)

def on_key_press(key):
    """Key press event handler / 按鍵事件處理"""
    if not controller.running:
        return
    
    try:
        # Check if it's a mapped key / 檢查是否為對應按鍵
        if key in KEY_MAPPINGS:
            command, description = KEY_MAPPINGS[key]
            key_name = get_key_name(key)
            
            # Run in background to avoid blocking / 背景執行避免阻塞
            threading.Thread(
                target=handle_key, 
                args=((f"{key_name} ({description})", command),), 
                daemon=True
            ).start()
            
        elif key == keyboard.Key.esc:
            print("\n👋 Exit program / 退出程式")
            controller.running = False
            return False
            
    except AttributeError:
        pass

def get_key_name(key):
    """Get key display name / 取得按鍵顯示名稱"""
    if key == keyboard.Key.up:
        return "↑"
    elif key == keyboard.Key.down:
        return "↓"
    elif key == keyboard.Key.left:
        return "←"
    elif key == keyboard.Key.right:
        return "→"
    elif key == keyboard.Key.enter:
        return "Enter"
    elif key == keyboard.Key.space:
        return "Space"
    elif hasattr(key, 'char') and key.char:
        return key.char
    else:
        return str(key)

def show_help():
    """Display usage instructions / 顯示使用說明"""
    print("🍎 Apple TV 完整鍵盤控制（已更新完整控制碼）")
    print("=" * 60)
    print("方向控制：")
    print("  ↑ ↓ ← →     完整方向鍵（包含正確的左右鍵）")
    print("\n功能按鍵：")
    print("  1           選單/返回 (Menu)")
    print("  2           確認/選擇 (OK) - 使用專用 OK 控制碼")
    print("  4           主畫面 (Home)")
    print("\n快速鍵：")
    print("  Enter       確認/選擇 (OK)")
    print("  ESC         退出程式")
    print("=" * 60)
    print("💡 提示：")
    print("• 數字鍵 2 和 Enter 現在使用專用的 OK 控制碼")
    print("• 左右方向鍵已修正，現在可正常使用")
    print("• 數字鍵 1 可以返回上層選單")
    print("• 數字鍵 4 回到主畫面")
    print("⚠️  安全設計：已移除可能觸發特殊頁面的按鍵")
    print("📱 如遇問題：執行 python apple_tv_rescue.py 救援")
    print()

def test_all_buttons():
    """Test all buttons / 測試所有按鈕"""
    if not controller.connect():
        print("❌ Unable to connect to RM Mini 3 (test) / 無法連接到 RM Mini 3 (測試)")
        return
    
    print("🧪 Test all button functions / 測試所有按鈕功能")
    print("-" * 40)
    
    test_sequence = [
        ("up", "上"),
        ("down", "下"),
        ("left", "左"),
        ("right", "右"),
        ("menu", "選單"),
        ("ok", "確認"),
        ("home", "主畫面")
    ]
    
    for cmd, desc in test_sequence:
        print(f"Testing {desc} / 測試 {desc} ({cmd})...")
        controller.send(cmd)
        time.sleep(2)
    
    print("✅ Test completed / 測試完成")

def main():
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_all_buttons()
        return
    
    show_help()
    
    if not controller.connect():
        print("❌ Unable to connect to RM Mini 3 / 無法連接到 RM Mini 3")
        return
    
    print("✅ Connected, starting key listener... / 已連接，開始監聽按鍵...")
    controller.running = True
    
    # Start keyboard listener / 開始監聽鍵盤
    with keyboard.Listener(on_press=on_key_press) as listener:
        try:
            listener.join()
        except KeyboardInterrupt:
            print("\nProgram interrupted / 程式中斷")

if __name__ == "__main__":
    main()