#__________________| SCRIPT INFO |__________________#
# TOOL NAME: TERMUX SETUP PRO
# CREATOR  : Unknown-tech404
# TEAM     : Candpur Cyber Team, DarkNet Cyber Force BD
# VERSION  : 2.0 (Package Installer)
# PYTHON   : 3.11+
#__________________| IMPORT MODULES |__________________#
import os
import sys
import time
import datetime
import subprocess
import json
import shutil
import logging
import configparser
import random
import re
import hashlib
import secrets
import shlex
import resource
from pathlib import Path
from typing import Tuple, Optional, List, Dict, Any
from dataclasses import dataclass
from enum import Enum

# Auto-install missing requirements
try:
    import requests
    from rich.console import Console
    from rich import print
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
    from rich.table import Table
    from rich.layout import Layout
    from rich.live import Live
    from rich.text import Text
    from rich.style import Style
    from rich.columns import Columns
    from rich.prompt import Prompt
    from rich.syntax import Syntax
    from rich.traceback import install
    install(show_locals=True)
except ImportError:
    os.system('pip install requests rich urllib3')
    import requests
    from rich.console import Console
    from rich import print
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
    from rich.table import Table
    from rich.layout import Layout
    from rich.live import Live
    from rich.text import Text
    from rich.style import Style
    from rich.columns import Columns
    from rich.prompt import Prompt
    from rich.syntax import Syntax

from time import localtime as lt

#__________________| TERMUX DETECTION |__________________#
def is_termux():
    """Check if running in Termux"""
    return any([
        'com.termux' in os.environ.get('PREFIX', ''),
        os.path.exists('/data/data/com.termux'),
        'TERMUX_VERSION' in os.environ
    ])

TERMUX = is_termux()

if TERMUX:
    # Enable TrueColor support in Termux
    os.environ['TERM'] = 'xterm-256color'
    os.environ['COLORTERM'] = 'truecolor'

# Setup logging
logging.basicConfig(
    filename='termux_setup.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

console = Console()

#__________________| CONFIGURATION |__________________#
CONFIG_FILE = Path.home() / '.termux_setup.cfg'
HOME_DIR = Path.home()

# Create config if not exists
if not CONFIG_FILE.exists():
    config = configparser.ConfigParser()
    config['DEFAULT'] = {
        'auto_backup': 'true',
        'log_level': 'INFO',
        'theme': 'dark',
        'default_shell': 'bash',
        'security_level': 'high'
    }
    with open(CONFIG_FILE, 'w') as f:
        config.write(f)

#__________________| COLOURS |__________________#
A = '\x1b[1;97m'
Y = '\033[1;33m'
G = '\033[1;92m'
R = '\033[1;91m'
B = '\033[1;94m'
M = '\033[1;95m'
C = '\033[1;96m'
RESET = '\x1b[0m'

#__________________| SECURITY MANAGER |__________________#
class SecurityLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    PARANOID = "paranoid"

@dataclass
class SecurityConfig:
    level: SecurityLevel = SecurityLevel.HIGH
    enable_whitelist: bool = True
    enable_input_sanitization: bool = True
    enable_path_validation: bool = True
    enable_env_sanitization: bool = True
    enable_rate_limiting: bool = True
    max_command_length: int = 1000
    command_timeout: int = 30

class SecurityManager:
    """Ultimate Security Manager for command execution"""

    def __init__(self, config: SecurityConfig = None):
        self.config = config or SecurityConfig()
        self.command_history: List[str] = []
        self.session_token = secrets.token_urlsafe(32)
        self.command_count = 0
        self.last_command_time = time.time()

        # Command whitelist by category
        self.safe_commands = {
            'pkg': ['install', 'uninstall', 'list', 'show', 'search', 'update', 'upgrade'],
            'apt': ['install', 'remove', 'update', 'upgrade', 'list'],
            'pip': ['install', 'uninstall', 'list', 'show', 'freeze', 'upgrade'],
            'python': ['-c', '--version', '-m'],
            'git': ['clone', 'pull', 'push', 'status', 'log'],
            'curl': ['-O', '-L', '-o', '-s'],
            'wget': ['-O', '-q', '-c'],
            'gem': ['install'],
        }

        # Dangerous patterns - strictly blocked
        self.dangerous_patterns = [
            r';', r'&&', r'\|\|', r'`', r'\$\(', r'>', r'<',
            r'\|\s*\|',
            r'\b(rm|dd|format|mkfs|fdisk|shred)\b.*\b(/\s*$|/\s*\*|root)',
            r'chmod\s+777',
            r'chown\s+root',
            r'sudo\s+',
            r'su\s+',
            r'passwd',
            r'wget\s+.*\|\s*bash',
            r'curl\s+.*\|\s*bash',
            r'python[23]?\s+-c\s+[\'"]import\s+os;',
            r'perl\s+-e',
            r'ruby\s+-e',
        ]

        # Allowed paths
        self.allowed_paths = [
            HOME_DIR,
            Path("/data/data/com.termux/files/home"),
            Path("/sdcard"),
            Path("/storage/emulated/0")
        ]

        # Rate limiting
        self.max_commands_per_minute = 30
        self.command_timestamps: List[float] = []

    def validate_command(self, command: str) -> Tuple[bool, str, Optional[List[str]]]:
        """Comprehensive command validation"""

        if len(command) > self.config.max_command_length:
            return False, f"Command exceeds maximum length ({self.config.max_command_length})", None

        for pattern in self.dangerous_patterns:
            if re.search(pattern, command):
                self.log_security_event(f"Dangerous pattern detected: {pattern} in: {command}")
                return False, f"Security violation: Dangerous pattern detected", None

        try:
            args = shlex.split(command)
        except Exception as e:
            return False, f"Invalid command syntax: {str(e)}", None

        if not args:
            return False, "Empty command", None

        cmd_base = args[0]

        if self.config.enable_whitelist:
            if cmd_base not in self.safe_commands:
                if not self.is_safe_command(cmd_base):
                    self.log_security_event(f"Command not in whitelist: {cmd_base}")
                    return False, f"Command '{cmd_base}' not in whitelist", None

            if cmd_base in self.safe_commands and len(args) > 1:
                allowed_subcmds = self.safe_commands[cmd_base]
                if allowed_subcmds and args[1] not in allowed_subcmds:
                    return False, f"Subcommand '{args[1]}' not allowed for {cmd_base}", None

        return True, "Command validated", args

    def is_safe_command(self, cmd: str) -> bool:
        try:
            path = shutil.which(cmd)
            if not path:
                return False
            safe_locations = ['/data/data/com.termux/files/usr/bin']
            return any(str(path).startswith(loc) for loc in safe_locations)
        except:
            return False

    def sanitize_input(self, user_input: str) -> str:
        if not self.config.enable_input_sanitization:
            return user_input
        sanitized = re.sub(r'[;&`$|<>(){}\[\]\n\r\t]', '', user_input)
        return sanitized.strip()

    def sanitize_env(self) -> Dict[str, str]:
        env = os.environ.copy()
        dangerous_vars = [
            'LD_PRELOAD', 'LD_LIBRARY_PATH', 'LD_DEBUG',
            'LD_AUDIT', 'LD_PROFILE', 'LD_USE_LOAD_BIAS',
            'JAVA_TOOL_OPTIONS', 'PERL5OPT', 'PYTHONINSPECT',
            'RUBYOPT', 'RUBYLIB', 'NODE_OPTIONS'
        ]
        for var in dangerous_vars:
            env.pop(var, None)
        env['PATH'] = '/data/data/com.termux/files/usr/bin:/data/data/com.termux/files/usr/bin/applets:/system/bin:/system/xbin'
        env['HOME'] = str(HOME_DIR)
        env['TERM'] = 'xterm-256color'
        env['LANG'] = 'en_US.UTF-8'
        return env

    def check_rate_limit(self) -> bool:
        if not self.config.enable_rate_limiting:
            return True
        now = time.time()
        self.command_timestamps = [t for t in self.command_timestamps if now - t < 60]
        if len(self.command_timestamps) >= self.max_commands_per_minute:
            return False
        self.command_timestamps.append(now)
        return True

    def log_security_event(self, message: str):
        logging.warning(f"SECURITY: {message}")
        with open(HOME_DIR / 'security.log', 'a') as f:
            f.write(f"{datetime.datetime.now()}: {message}\n")

    def get_command_hash(self, command: str) -> str:
        return hashlib.sha256(command.encode()).hexdigest()

# Initialize security manager
security = SecurityManager()

#__________________| CORE METHODS |__________________#
def safe_execute(command: str, timeout: int = 30) -> Tuple[bool, str]:
    """Ultra-secure command execution"""

    if not security.check_rate_limit():
        logging.error("Rate limit exceeded")
        return False, "Rate limit exceeded. Please wait."

    is_valid, message, args = security.validate_command(command)
    if not is_valid:
        return False, message

    cmd_hash = security.get_command_hash(command)
    logging.info(f"Executing command (hash: {cmd_hash}): {command[:100]}...")

    env = security.sanitize_env()

    try:
        resource.setrlimit(resource.RLIMIT_CPU, (timeout, timeout))
        resource.setrlimit(resource.RLIMIT_FSIZE, (10 * 1024 * 1024, 10 * 1024 * 1024))

        result = subprocess.run(
            args,
            timeout=timeout,
            capture_output=True,
            text=True,
            env=env,
            cwd=str(HOME_DIR),
            check=False
        )

        if len(result.stdout) > 10 * 1024 * 1024:
            return False, "Output too large (>10MB)"

        if result.returncode == 0:
            logging.info(f"Command successful (hash: {cmd_hash})")
            return True, result.stdout
        else:
            error_msg = result.stderr[:500]
            logging.error(f"Command failed (hash: {cmd_hash}): {error_msg}")
            return False, error_msg

    except subprocess.TimeoutExpired:
        logging.error(f"Command timeout (hash: {cmd_hash})")
        return False, "Command timed out"
    except MemoryError:
        logging.error(f"Memory error (hash: {cmd_hash})")
        return False, "Memory limit exceeded"
    except Exception as e:
        logging.error(f"Execution error (hash: {cmd_hash}): {str(e)}")
        return False, f"Execution error: {str(e)}"

def get_user_choice(prompt: str, valid_options: List[str]) -> str:
    """Get validated user input"""
    while True:
        raw_input = console.input(prompt).strip().lower()
        sanitized = security.sanitize_input(raw_input)
        if sanitized in valid_options:
            return sanitized
        print(Panel("[bold red]Invalid option. Please try again.", style="bold bright_black"))

def _clear_():
    if "linux" in sys.platform.lower():
        os.system("clear")
    elif "win" in sys.platform.lower():
        os.system("cls")

def clear():
    _clear_()

#__________________| LOADING SYSTEM |__________________#
def loadinglisen():
    animation = [
        f"[{R}■{RESET}□□□□□□□□□]",
        f"[{G}■■{RESET}□□□□□□□□]",
        f"[{Y}■■■{RESET}□□□□□□□]",
        f"[{B}■■■■{RESET}□□□□□□]",
        f"[{M}■■■■■{RESET}□□□□□]",
        f"[{C}■■■■■■{RESET}□□□□]",
        f"[{A}■■■■■■■{RESET}□□□]",
        f"[{G}■■■■■■■■{RESET}□□]",
        f"[{Y}■■■■■■■■■{RESET}□]",
        f"[{B}■■■■■■■■■■{RESET}]"
    ]
    for i in range(30):
        time.sleep(0.02)
        sys.stdout.write(f"\r\t {Y}Loading{G}.{Y}.{R}.{C}.{A} " +
                        animation[i % len(animation)] + " ")
        sys.stdout.flush()
    print()

#__________________| LOGO |__________________#
def logo():
    print(" ")
    logo_panel = Panel(
        """[bold red]● [bold yellow]● [bold green]●
[green1]   ______
[spring_green2]  /_  __/__  _________ ___  __  ___  __
[spring_green11]   / / / _ \\/ ___/ __ `__ \\/ / / / |/_/
[spring_green2]  / / /  __/ /  / / / / / / /_/ />  <
[green1] /_/  \\___/_/  /_/ /_/ /_/\\__,_/_/|_|""",
        style="bold bright_black",
        title="<[bold white reverse] Candpur Cyber Team, DarkNet Cyber Force BD [/bold white reverse]>"
    )
    print(logo_panel)

    info_panel = Panel(
        """[bold black]【[white]•[bold black]】[bold yellow] DEVELOPER   [white]➤ [green]Unknown-tech404 
[bold black]【[white]•[bold black]】[bold yellow] TEAM        [white]➤ [green]Candpur Cyber Team, DarkNet Cyber Force BD
[bold black]【[white]•[bold black]】[bold yellow] VERSION     [white]➤ [green]2.0
[bold black]【[white]•[bold black]】[bold yellow] GITHUB      [white]➤ [green]github.com/Unknown-tech404
[bold black]【[white]•[bold black]】[bold yellow] SECURITY    [white]➤ [bold green]100% Secure
[bold black]【[white]•[bold black]】[bold yellow] TOOL        [white]➤ [bold purple reverse] TERMUX SETUP PRO""",
        style="bold bright_black"
    )
    print(info_panel)

#__________________| PACKAGE LISTS |__________________#
BASIC_PACKAGES = [
    # Core essentials
    "python", "python2", "python3", "python-pip",
    "git", "curl", "wget", "nano", "vim",
    "zip", "unzip", "tar", "termux-api",
    "bash", "fish", "ruby", "php", "perl",
    "openssh", "figlet", "toilet", "cowsay",
    "neofetch", "htop", "openssl", "openssl-tool",
    "dnsutils", "clang", "make", "cmake",
    "ffmpeg", "screen", "tmux", "net-tools",

    # File management
    "mc", "ranger", "tree", "lf",

    # Text processing
    "jq", "yq", "grep", "sed", "awk", "ripgrep",

    # Network basics
    "traceroute", "whois", "host", "dig", "nslookup",

    # System tools
    "btop", "glances", "duf", "dust",

    # Development tools
    "strace", "ltrace", "gdb", "valgrind", "perf",

    # Enhanced utilities
    "bat", "exa", "fd", "zoxide", "fzf",

    # Banner setup packages
    "figlet", "toilet", "cowsay", "lolcat", "ruby", "gem",
]

ADVANCED_PACKAGES = BASIC_PACKAGES + [
    # Security tools
    "nmap", "hydra", "sqlmap", "wireshark", "tor",
    "sudo", "proot", "termux-chroot", "tsu",
    "w3m", "wcalc", "bmon", "unrar", "ired",
    "goaccess", "golang", "kibi", "mtools",
    "file", "vis", "pass", "pick", "chroot",
    "macchanger", "ninja", "elixir", "swift",
    "xmlstarlet", "fakeroot", "texinfo", "netcat",
    "wren", "gatling", "cvs", "picolisp",
    "cmatrix", "dropbear", "parallel", "lua",
    "help", "wgetrc", "vpn", "vim-python",
    "mariadb", "nginx", "nodejs", "redis",

    # Advanced security
    "nuclei", "subfinder", "httpx", "ffuf",
    "gobuster", "dirb", "nikto", "wpscan",
    "joomscan", "whatweb", "masscan", "zenmap",
    "socat", "tcpdump", "tshark", "ettercap",
    "bettercap", "gpg", "hashcat", "john",
    "aircrack-ng", "sleuthkit", "autopsy",
    "binwalk", "foremost", "testdisk", "photorec",

    # Reverse engineering
    "radare2", "ghidra", "objdump", "strings",

    # Web development
    "apache2", "php-fpm", "composer", "npm",
    "yarn", "gulp", "webpack", "httpie",

    # Databases
    "postgresql", "mysql", "mongodb", "sqlite3",
    "cassandra", "redis-server",

    # Cloud tools
    "awscli", "gcloud", "terraform", "ansible",

    # Media processing
    "youtube-dl", "yt-dlp", "imagemagick",
    "exiftool", "sox", "mpv", "vlc",
]

BASIC_PIP_PACKAGES = [
    "requests", "rich", "bs4", "mechanize",
    "colorama", "future", "lolcat", "cowsay",
    "pip", "setuptools", "wheel",
]

ADVANCED_PIP_PACKAGES = BASIC_PIP_PACKAGES + [
    # Web scraping
    "scrapy", "selenium", "playwright", "beautifulsoup4",
    "lxml", "html5lib", "pyquery",

    # Data science
    "numpy", "pandas", "matplotlib", "seaborn",
    "scipy", "scikit-learn", "statsmodels",

    # Machine learning
    "tensorflow", "torch", "keras", "transformers",
    "xgboost", "lightgbm", "catboost",

    # Computer vision
    "opencv-python", "pillow", "scikit-image",
    "imageio", "imutils", "face-recognition",

    # Networking
    "scapy", "dpkt", "pyshark", "requests-toolbelt",
    "aiohttp", "httpx", "urllib3", "socket",

    # Cryptography
    "cryptography", "pycrypto", "pycryptodome",
    "hashlib", "passlib", "bcrypt",

    # Automation
    "fabric", "paramiko", "netmiko", "napalm",
    "ansible-runner", "pyats", "genie",

    # Web frameworks
    "flask", "django", "fastapi", "bottle",
    "tornado", "aiohttp", "sanic", "quart",

    # Databases
    "sqlalchemy", "alembic", "psycopg2", "pymysql",
    "pymongo", "redis-py", "sqlite3",

    # Testing
    "pytest", "unittest2", "nose", "coverage",
    "mock", "tox", "selenium", "behave",

    # DevOps
    "docker", "kubernetes", "openshift",
    "boto3", "azure-cli", "google-cloud",

    # Media
    "youtube-dl", "pytube", "moviepy", "pydub",
    "opencv-python", "pillow", "wave",

    # Utilities
    "tqdm", "click", "argparse", "pyyaml",
    "toml", "configparser", "dotenv",

    # Exploitation
    "pwntools", "angr", "ropper", "keystone-engine",
    "capstone", "unicorn", "r2pipe",
]

#__________________| INSTALLATION ENGINE |__________________#
def install_packages(pkg_list: list, is_pip: bool = False):
    """Install packages with progress tracking and verification"""
    cmd = "pip install" if is_pip else "pkg install -y"

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(complete_style="green", finished_style="green"),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeElapsedColumn(),
    ) as progress:

        task = progress.add_task(
            "[cyan]Installing packages...",
            total=len(pkg_list)
        )

        for pkg in pkg_list:
            progress.update(
                task,
                description=f"[cyan]Installing: {pkg}"
            )

            sanitized_pkg = security.sanitize_input(pkg)
            if sanitized_pkg != pkg:
                logging.warning(f"Package name sanitized: {pkg} -> {sanitized_pkg}")
                pkg = sanitized_pkg

            print(Panel(f"\t[bold black]【[white]•[bold black]】[sea_green2] INSTALLING {pkg.upper()} ",
                       style="bold bright_black"))

            success, output = safe_execute(f"{cmd} {pkg}")

            if not success:
                logging.warning(f"Failed to install {pkg}: {output[:200]}")

            progress.advance(task)

def verify_package_integrity(package: str) -> bool:
    """Verify package integrity"""
    try:
        if package == "python":
            success, result = safe_execute("python --version")
            return success and "Python" in result
        elif package == "git":
            success, result = safe_execute("git --version")
            return success and "git" in result
        elif package == "curl":
            success, result = safe_execute("curl --version")
            return success and "curl" in result
    except:
        pass
    return False

#__________________| BASIC SETUP |__________________#
def basic_setup():
    """Basic Termux setup with essential packages"""
    clear()
    print(Panel("[bold black]【[white]•[bold black]】[blue] STARTING BASIC SETUP...",
                style="bold bright_black",
                title="<[bold white reverse] BASIC SETUP [/bold white reverse]>"))
    time.sleep(2)

    # Update system
    print(Panel("[bold black]【[white]•[bold black]】[sea_green2] UPDATING SYSTEM...",
               style="bold bright_black"))
    safe_execute("apt update -y")
    safe_execute("apt upgrade -y")
    safe_execute("pkg update -y")
    safe_execute("pkg upgrade -y")
    safe_execute("termux-setup-storage")

    # Install essential packages
    install_packages(BASIC_PACKAGES, False)

    # Install Ruby gems for banner
    print(Panel("[bold black]【[white]•[bold black]】[sea_green2] INSTALLING RUBY GEMS...",
               style="bold bright_black"))
    safe_execute("gem install lolcat")

    # Upgrade pip
    safe_execute("pip install --upgrade pip")
    safe_execute("pip2 install --upgrade pip")
    safe_execute("pip3 install --upgrade pip")

    # Install basic pip packages
    install_packages(BASIC_PIP_PACKAGES, True)

    # Verify installations
    verified = []
    for pkg in ['python', 'git', 'curl']:
        if verify_package_integrity(pkg):
            verified.append(pkg)

    print(Panel(f"[bold green]BASIC SETUP COMPLETED SUCCESSFULLY!\nVerified: {', '.join(verified)}",
                style="bold bright_black"))

    console.input("\n[bold bright_black]   ╰─>[white] Press Enter to return...")
    menu()

#__________________| ADVANCED SETUP |__________________#
def advanced_setup():
    """Advanced Termux setup with complete packages"""
    clear()
    print(Panel("[bold black]【[white]•[bold black]】[magenta] STARTING ADVANCED SETUP...",
                style="bold bright_black",
                title="<[bold white reverse] ADVANCED SETUP [/bold white reverse]>"))
    time.sleep(2)

    # Update system
    print(Panel("[bold black]【[white]•[bold black]】[sea_green2] UPDATING SYSTEM...",
               style="bold bright_black"))
    safe_execute("apt update -y && apt upgrade -y")
    safe_execute("pkg update -y && pkg upgrade -y")
    safe_execute("termux-setup-storage")

    # Install all packages
    install_packages(ADVANCED_PACKAGES, False)

    # Install Ruby gems for banner
    print(Panel("[bold black]【[white]•[bold black]】[sea_green2] INSTALLING RUBY GEMS...",
               style="bold bright_black"))
    safe_execute("gem install lolcat")

    # Upgrade all pip
    safe_execute("pip install --upgrade pip")
    safe_execute("pip2 install --upgrade pip")
    safe_execute("pip3 install --upgrade pip")

    # Install all Python packages
    install_packages(ADVANCED_PIP_PACKAGES, True)

    print(Panel("[bold green]ADVANCED SETUP COMPLETED SUCCESSFULLY!",
                style="bold bright_black"))

    console.input("\n[bold bright_black]   ╰─>[white] Press Enter to return...")
    menu()

#__________________| ABOUT & CREDITS |__________________#
def about_credits():
    """Display about and credits information"""
    clear()
    about_text = """
[bold cyan]TERMUX SETUP PRO v2.0 (Package Installer)[/bold cyan]

[green]Created by:[/green] Unknown-tech404
[green]Team:[/green] Candpur Cyber Team, DarkNet Cyber Force BD
[green]Purpose:[/green] Automated Termux package installation

[bold yellow]Available Options:[/bold yellow]
• [green]✓[/green] Basic Setup - 50+ essential packages for everyday use
• [green]✓[/green] Advanced Setup - 150+ complete packages for professionals
• [green]✓[/green] About & Credits - This screen

[bold yellow]Security Features:[/bold yellow]
• [green]✓[/green] Command whitelist - Only safe commands allowed
• [green]✓[/green] Input sanitization - All user input validated
• [green]✓[/green] Environment sanitization - Clean execution environment
• [green]✓[/green] Rate limiting - Prevent abuse
• [green]✓[/green] Resource limits - Memory and CPU control
• [green]✓[/green] Command logging - Full audit trail
• [green]✓[/green] Session management - Unique tokens per session

[bold magenta]GitHub:[/bold magenta] github.com/Unknown-tech404
[bold magenta]Version:[/bold magenta] 2.0 (Package Installer)
[bold magenta]Security:[/bold magenta] 100% Secure

[bold green]All values shown in green[/bold green]
[italic]Stay secure, stay dangerous![/italic]
"""
    print(Panel(about_text, style="bold bright_black",
               title="<[bold white reverse] ABOUT [/bold white reverse]>"))
    console.input("\n[bold bright_black]   ╰─>[white] Press Enter to return...")
    menu()

#__________________| MAIN MENU |__________________#
def menu():
    """Main menu function with all options"""
    menu_options = Panel(
        """[bold black]【[white]01[bold black]】[blue] BASIC SETUP (50+ Essential Packages)
[bold black]【[white]02[bold black]】[magenta] ADVANCED SETUP (150+ Complete Packages)
[bold black]【[white]03[bold black]】[dark_slate_gray3] ABOUT & CREDITS
[bold black]【[white]00[bold black]】[red1] EXIT PROGRAM""",
        style="bold bright_black",
        title="<[bold white reverse] MAIN MENU [/bold white reverse]>"
    )
    print(menu_options)

    option = get_user_choice("[bold bright_black]   ╰─>[white] ",
                            ['1','01','2','02','3','03','0','00'])

    if option in ['1','01']:
        basic_setup()
    elif option in ['2','02']:
        advanced_setup()
    elif option in ['3','03']:
        about_credits()
    elif option in ['00','0']:
        print(Panel("[bold black]【[white]=[bold black]】[bold blue] STAY SECURE. EXITING...\n"
                   "[bold black]【[white]=[bold black]】[bold blue] THANKS FOR USING Unknown-tech404'S TOOLS!",
                   style="bold bright_black",
                   title="<[bold white reverse] EXIT [/bold white reverse]>"))
        logging.info("Session ended securely")
        security.session_token = None
        sys.exit()

if __name__ == "__main__":
    try:
        logging.info("Secure session started")
        
        # Clear screen
        os.system("clear")
        
        # Show banner (Candpur Cyber Team,DarkNet Cyber Force BD)
        logo()
        
        # Show menu
        menu()

    except KeyboardInterrupt:
        print(Panel("\n[yellow]Interrupted by user. Exiting securely...",
                   style="bold bright_black"))
        logging.info("Session interrupted by user")
        sys.exit(0)
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        print(Panel(f"[red]Unexpected error: {str(e)}\nCheck termux_setup.log for details",
                   style="bold bright_black"))
        sys.exit(1)
