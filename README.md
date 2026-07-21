# 🔥 TERMUX SETUP PRO v2.0

<p align="center">
  <img src="https://img.shields.io/badge/Version-2.0-brightgreen" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue" alt="Python">
  <img src="https://img.shields.io/badge/Security-100%25-success" alt="Security">
  <img src="https://img.shields.io/badge/Platform-Termux-orange" alt="Platform">
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
  <img src="https://img.shields.io/badge/Team-CCT%20%26%20DNCFB-purple" alt="Team">
</p>

<p align="center">
  <b>Professional Termux Package Installer & Environment Setup Tool</b><br>
  Created by <a href="https://github.com/Unknown-tech404">Unknown-tech404</a> | Teams: Candpur Cyber Team & DarkNet Cyber Force BD
</p>

---

## 🎯 OVERVIEW

**Termux Setup Pro** is a powerful, automated package installation tool designed to transform your Termux into a complete development and security environment. With two installation modes and enterprise-grade security features, it's the ultimate solution for Termux users.

This tool handles everything from essential package installation to professional-grade tool deployment, all wrapped in a beautiful, user-friendly interface powered by the Rich library.

---

## ✨ FEATURES

### 🚀 **Core Features**

| Feature | Description |
|---------|-------------|
| **Basic Setup** | 50+ essential packages for everyday use |
| **Advanced Setup** | 150+ complete packages for professionals |
| **About & Credits** | Detailed tool information |

### 🛡️ **Security Features**

| Security Layer | Implementation |
|----------------|----------------|
| Command Whitelist | Only safe, pre-approved commands |
| Input Sanitization | All user input validated |
| Environment Sanitization | Clean execution environment |
| Rate Limiting | Max 30 commands per minute |
| Resource Limits | CPU, memory, output size control |
| Session Management | Unique tokens per session |
| Command Logging | Complete audit trail |

---

## 📦 INSTALLATION

### Method 1: Direct Download
```bash
# Update Termux
pkg update && pkg upgrade

# Install required packages
pkg install python git -y

# Clone repository
git clone https://github.com/Unknown-tech404/TERMUX_SETUP.git

# Navigate to directory
cd TERMUX_SETUP

# Install Python dependencies
pip install -r requirements.txt

# Run the tool
python setup.py
```

### Method 2: One-Line Installation
```bash
pkg update && pkg upgrade -y && pkg install python git -y && git clone https://github.com/Unknown-tech404/TERMUX_SETUP.git && cd TERMUX_SETUP && pip install rich requests && python setup.py
```

### Method 3: Manual Setup
```bash
pkg update
pkg upgrade
pkg install python
pkg install git
pip install rich requests
git clone https://github.com/Unknown-tech404/TERMUX_SETUP.git
cd TERMUX_SETUP
python setup.py
```

---

## 🎮 USAGE

### Main Menu Options
```bash
┌─────────────────────────────────────────┐
│ MAIN MENU                               │
├─────────────────────────────────────────┤
│ 01 • BASIC SETUP                        │
│ (50+ Essential Packages)                │
│                                         │
│ 02 • ADVANCED SETUP                     │
│ (150+ Complete Packages)                │
│                                         │
│ 03 • ABOUT & CREDITS                    │
│ (Tool Information)                      │
│                                         │
│ 00 • EXIT PROGRAM                       │
└─────────────────────────────────────────┘
```

### Navigation
- Use number keys (01-03) to select options
- Press `00` to exit
- Follow on-screen prompts for inputs
- Press Enter to continue after operations

---

## 📦 PACKAGE LISTS

### Basic Setup (50+ Packages)

| Category | Packages |
|----------|----------|
| **Core Essentials** | python, python2, python3, python-pip, git, curl, wget |
| **Editors** | nano, vim, mc, ranger |
| **Networking** | traceroute, whois, dig, host, nslookup, net-tools |
| **System Tools** | neofetch, htop, btop, glances, duf, dust |
| **Utilities** | ffmpeg, screen, tmux, tree, lf |
| **Languages** | ruby, php, perl, lua |
| **Security** | openssl, openssl-tool, dnsutils |
| **Text Processing** | grep, sed, awk, jq, yq, ripgrep |
| **Development** | clang, make, cmake, strace, ltrace, gdb, valgrind, perf |
| **Enhanced Utils** | bat, exa, fd, zoxide, fzf |
| **Banner Tools** | figlet, toilet, cowsay, lolcat |
| **File Management** | zip, unzip, tar, termux-api |

### Advanced Setup (150+ Packages)

*All Basic Setup packages plus:*

| Category | Packages |
|----------|----------|
| **Security Tools** | nmap, hydra, sqlmap, wireshark, tor, sudo, proot, termux-chroot, tsu |
| **Advanced Security** | nuclei, subfinder, httpx, ffuf, gobuster, dirb, nikto, wpscan, joomscan, whatweb, masscan, zenmap |
| **Network Tools** | socat, tcpdump, tshark, ettercap, bettercap, netcat, dropbear |
| **Exploitation** | gpg, hashcat, john, aircrack-ng, macchanger |
| **Forensics** | sleuthkit, autopsy, binwalk, foremost, testdisk, photorec |
| **Reverse Engineering** | radare2, ghidra, objdump, strings |
| **Web Development** | apache2, php-fpm, composer, npm, yarn, gulp, webpack, httpie, nginx, nodejs |
| **Databases** | postgresql, mysql, mongodb, sqlite3, cassandra, redis-server, mariadb |
| **Cloud Tools** | awscli, gcloud, terraform, ansible |
| **Media Processing** | youtube-dl, yt-dlp, imagemagick, exiftool, sox, mpv, vlc |
| **Languages** | golang, elixir, swift, wren, picolisp |
| **Additional** | w3m, wcalc, bmon, unrar, ired, goaccess, kibi, mtools, file, vis, pass, pick, chroot, ninja, xmlstarlet, fakeroot, texinfo, cvs, cmatrix, parallel, help, wgetrc, vpn, vim-python, redis |

### Python Packages (70+)

**Basic Python Packages:**
| Category | Packages |
|----------|----------|
| **Core** | requests, rich, bs4, mechanize, colorama, future, lolcat, cowsay |
| **PIP** | pip, setuptools, wheel |

**Advanced Python Packages (All Basic +):**
| Category | Packages |
|----------|----------|
| **Web Scraping** | scrapy, selenium, playwright, beautifulsoup4, lxml, html5lib, pyquery |
| **Data Science** | numpy, pandas, matplotlib, seaborn, scipy, scikit-learn, statsmodels |
| **Machine Learning** | tensorflow, torch, keras, transformers, xgboost, lightgbm, catboost |
| **Computer Vision** | opencv-python, pillow, scikit-image, imageio, imutils, face-recognition |
| **Networking** | scapy, dpkt, pyshark, requests-toolbelt, aiohttp, httpx, urllib3, socket |
| **Cryptography** | cryptography, pycrypto, pycryptodome, hashlib, passlib, bcrypt |
| **Automation** | fabric, paramiko, netmiko, napalm, ansible-runner, pyats, genie |
| **Web Frameworks** | flask, django, fastapi, bottle, tornado, aiohttp, sanic, quart |
| **Databases** | sqlalchemy, alembic, psycopg2, pymysql, pymongo, redis-py, sqlite3 |
| **Testing** | pytest, unittest2, nose, coverage, mock, tox, selenium, behave |
| **DevOps** | docker, kubernetes, openshift, boto3, azure-cli, google-cloud |
| **Media** | youtube-dl, pytube, moviepy, pydub, opencv-python, pillow, wave |
| **Utilities** | tqdm, click, argparse, pyyaml, toml, configparser, dotenv |
| **Exploitation** | pwntools, angr, ropper, keystone-engine, capstone, unicorn, r2pipe |

---

## 📋 REQUIREMENTS

### Minimum Requirements
- **OS:** Android 7.0+
- **RAM:** 2GB+
- **Storage:** 500MB free space
- **Termux:** Latest version from F-Droid
- **Internet:** Required for package installation

### Recommended Requirements
- **OS:** Android 10+
- **RAM:** 4GB+
- **Storage:** 2GB+ free space
- **Internet:** High-speed connection

---

## 📦 DEPENDENCIES

```python
Python >= 3.11
rich >= 13.0.0
requests >= 2.31.0
urllib3 >= 2.0.0
```

---

## ⚠️ DISCLAIMER

> **IMPORTANT:** This tool is for **educational purposes only**. The creators and contributors are not responsible for any misuse or damage caused by this tool. Users are responsible for complying with all applicable local, state, national, and international laws.

**By using this tool, you agree:**
- You will not use it for illegal purposes
- You will respect others' privacy
- You accept full responsibility for your actions
- You understand the risks involved

---

## 👥 CREDITS

### Creator
- **Unknown-tech404**

### Teams
- **Candpur Cyber Team** - Official Team
- **DarkNet Cyber Force BD** - Official Team

---

## 📝 CHANGELOG

### Version 2.0 (Current)
- 🔥 Complete rebuild with focus on package installation
- ✅ Basic Setup with 50+ essential packages
- ✅ Advanced Setup with 150+ complete packages
- 🛡️ Enhanced security features
- 🎨 Beautiful Rich-powered interface
- 📊 Professional About & Credits section

### Version 1.0
- Initial release
- Full feature set including banners, optimization, and verification

---

## 🔧 COMMON ISSUES & SOLUTIONS

### Issue: Permission Denied
```bash
# Fix: Grant storage permissions
termux-setup-storage
```

### Issue: Package Installation Fails
```bash
# Fix: Update package lists
pkg update && pkg upgrade
```

### Issue: Python Module Not Found
```bash
# Fix: Install required modules
pip install -r requirements.txt
```

---

## ⭐ SUPPORT

If you find this tool useful, please consider:
- Giving a ⭐ star on GitHub
- Following [@Unknown-tech404](https://github.com/Unknown-tech404)
- Sharing with friends
- Reporting bugs
- Contributing code

---

## 📞 CONTACT

- **GitHub:** [Unknown-tech404](https://github.com/Unknown-tech404)
- **Repository:** [TERMUX_SETUP](https://github.com/Unknown-tech404/TERMUX_SETUP)

---

<p align="center">
  <b>Stay Secure, Stay Dangerous!</b><br>
  <img src="https://img.shields.io/badge/Made%20with-Python-1f425f.svg" alt="Made with Python">
  <img src="https://img.shields.io/badge/Maintained%3F-yes-green.svg" alt="Maintained">
  <img src="https://img.shields.io/github/issues/Unknown-tech404/TERMUX_SETUP" alt="Issues">
  <img src="https://img.shields.io/github/forks/Unknown-tech404/TERMUX_SETUP" alt="Forks">
  <img src="https://img.shields.io/github/stars/Unknown-tech404/TERMUX_SETUP" alt="Stars">
</p>

<p align="center">
  <b>© 2026 Candpur Cyber Team & DarkNet Cyber Force BD. All rights reserved.</b>
</p>
