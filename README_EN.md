# Apple TV 2nd Generation Control System

A complete solution for controlling Apple TV 2nd Generation (A1378) using Broadlink RM Mini 3 infrared controller and computer keyboard.

## ✨ Key Features

- 🎮 **Direct Keyboard Control** - Use arrow keys and number keys to control Apple TV
- 🔧 **Plug-and-Play** - Pre-verified infrared codes included, no manual learning required
- 💻 **Cross-Platform Support** - Compatible with macOS, Windows, and Linux systems
- ⚡ **Real-time Response** - Low-latency key response for smooth operation experience

## 🎯 Supported Devices

- **Apple TV**: 2nd Generation (A1378, 2010 model)
- **IR Controller**: Broadlink RM Mini 3
- **Control Device**: Any computer with Python support

## 📋 Key Mappings

### Basic Navigation
| Key | Function | Description |
|-----|----------|-------------|
| ↑ ↓ ← → | Direction Control | Menu navigation and item selection |

### Function Keys
| Key | Function | Apple TV Command |
|-----|----------|-------------------|
| **1** | Menu | Menu/Return to previous level |
| **2** | Select | Confirm selection/Enter item |
| **4** | Home | Return to home screen |
| **Enter** | Select | Confirm selection (alternative key) |

### System Control
| Key | Function |
|-----|----------|
| **ESC** | Exit control program |

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Network Setup
Ensure RM Mini 3 and control computer are on the same WiFi network, with RM Mini 3 IP address set to `192.168.0.24`.

### 3. Run Program
```bash
python apple_tv_complete.py
```

### 4. Start Controlling
After program startup, it will automatically connect to RM Mini 3, then you can use keyboard to control Apple TV.

## 🧪 Test Function

Run complete key testing:
```bash
python apple_tv_complete.py test
```

This will test all key functions sequentially with 2-second intervals.

## 💡 Usage Tips

### Menu Navigation
- Use **arrow keys** to move cursor in menus
- Use **number key 2** or **Enter** to select items
- Use **number key 1** to return to previous menu level

### Home Screen Operation
- **Number key 4** returns to home screen anytime
- Use arrow keys to select different applications
- **Number key 2** or **Enter** to launch selected app

### System Settings
- In WiFi settings page, use **number key 2** for confirmation
- Use **number key 1** to cancel or return from settings

## 📁 Project Structure

```
rm_mini_3/
├── apple_tv_complete.py      # Main control program
├── requirements.txt          # Python package requirements
├── README.md                # Project documentation (Chinese)
├── README_EN.md             # Project documentation (English)
└── venv/                    # Python virtual environment
```

## ⚙️ System Requirements

### Software Requirements
- **Python**: 3.7 or newer
- **Operating System**: macOS, Windows, Linux

### Hardware Requirements
- **Broadlink RM Mini 3**: IP address 192.168.0.24
- **Apple TV**: 2nd Generation (A1378)
- **WiFi Network**: Control device and RM Mini 3 must be on same network

### Python Packages
```
broadlink>=0.18.0
pynput>=1.7.0
```

## 🔧 Troubleshooting

### Connection Issues
1. **Check Network**: Confirm RM Mini 3 and computer are on same WiFi network
2. **Verify IP**: Ensure RM Mini 3 IP address is 192.168.0.24
3. **Restart Devices**: Restart RM Mini 3 and router

### Control Issues
1. **Check Distance**: Ensure RM Mini 3 is within effective range of Apple TV (recommended 1-3 meters)
2. **Avoid Obstruction**: Ensure no obstacles between IR transmitter and receiver
3. **Verify Device**: Confirm Apple TV model is 2nd Generation (A1378)

### macOS Permission Issues
First run requires keyboard monitoring permission authorization:
1. Go to "System Preferences" → "Security & Privacy" → "Privacy"
2. Select "Accessibility"
3. Add and authorize Terminal or your terminal application

## 📚 Technical Information

### Control Code Sources
All infrared control codes sourced from [IRDB Database](https://github.com/probonopd/irdb), tested and verified for Apple TV 2nd Generation compatibility.

### Communication Protocol
- Uses Broadlink protocol for RM Mini 3 communication
- Standard infrared 38kHz carrier frequency
- Supports both learning mode and preset code mode

---

**Project Status**: ✅ Complete and tested  
**Last Updated**: September 2024  
**Version**: 1.0.0