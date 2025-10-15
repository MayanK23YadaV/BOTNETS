"""
Educational Botnet - Stealth and Evasion Techniques  
WARNING: FOR EDUCATIONAL USE ONLY IN CONTROLLED ENVIRONMENTS
UNAUTHORIZED USE IS ILLEGAL

This module demonstrates various stealth and evasion techniques used by malware.
All implementations include safety controls and educational warnings.
"""

import os
import sys
import time
import random
import hashlib
import platform
import psutil
import logging
from datetime import datetime
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64

logger = logging.getLogger(__name__)

class StealthTechniques:
    def __init__(self, config=None):
        self.config = config or {}
        self.platform = platform.system().lower()
        self.educational_mode = self.config.get('education', {}).get('demonstration_mode', True)
        self.encryption_key = self._derive_key()
        
        if self.educational_mode:
            self._show_educational_warning()
    
    def _show_educational_warning(self):
        """Display educational warning about stealth techniques"""
        warning = """
        ═══════════════════════════════════════════════════════════════
        EDUCATIONAL WARNING: STEALTH TECHNIQUES DEMONSTRATION
        
        This module demonstrates malware stealth and evasion techniques
        for educational purposes only. These techniques help understand
        how malware avoids detection and how to build better defenses.
        
        ⚠️  FOR EDUCATIONAL ANALYSIS ONLY
        ⚠️  DO NOT USE FOR MALICIOUS PURPOSES  
        ⚠️  UNDERSTAND TO DEFEND BETTER
        ═══════════════════════════════════════════════════════════════
        """
        print(warning)
        logger.warning("Stealth techniques demonstration started in educational mode")
    
    def _derive_key(self):
        """Derive encryption key for educational demonstrations"""
        password = b"educational_demo_key"
        salt = b"demo_salt_12345"
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password))
        return key
    
    def demonstrate_process_masquerading(self):
        """Demonstrate process masquerading techniques (educational only)"""
        logger.info("DEMO: Process masquerading techniques")
        
        # Common legitimate process names that malware might mimic
        legitimate_processes = [
            "svchost.exe",
            "explorer.exe", 
            "winlogon.exe",
            "lsass.exe",
            "csrss.exe",
            "smss.exe",
            "system",
            "chrome.exe",
            "firefox.exe"
        ]
        
        print("Process Masquerading Techniques:")
        print("=" * 40)
        
        # Technique 1: Name similarity
        print("1. Name Similarity Attack:")
        for proc in legitimate_processes[:5]:
            fake_name = self._generate_similar_name(proc)
            print(f"   Legitimate: {proc} -> Malicious: {fake_name}")
        
        # Technique 2: Process injection simulation
        print("\n2. Process Injection Techniques:")
        injection_methods = [
            "DLL Injection",
            "Process Hollowing", 
            "Thread Execution Hijacking",
            "Atom Bombing",
            "Manual DLL Loading"
        ]
        
        for method in injection_methods:
            print(f"   - {method}")
            logger.info(f"DEMO: Would demonstrate {method}")
        
        # Technique 3: Hide in legitimate locations
        print("\n3. Legitimate Location Hiding:")
        legitimate_paths = [
            "C:\\Windows\\System32\\",
            "C:\\Windows\\SysWOW64\\",
            "C:\\Program Files\\Common Files\\",
            "C:\\Users\\Public\\Documents\\"
        ]
        
        for path in legitimate_paths:
            print(f"   - Hide malware in: {path}")
        
        print("✓ Process masquerading techniques demonstrated")
        return True
    
    def _generate_similar_name(self, legitimate_name):
        """Generate a similar-looking malicious process name"""
        base_name = legitimate_name.replace('.exe', '')
        
        variations = [
            base_name + '32.exe',
            base_name + '_host.exe', 
            base_name + 'svc.exe',
            base_name.replace('o', '0') + '.exe',  # Replace O with 0
            base_name + 'x.exe'
        ]
        
        return random.choice(variations)
    
    def demonstrate_encrypted_communication(self):
        """Demonstrate encrypted communication techniques"""
        logger.info("DEMO: Encrypted communication techniques")
        
        print("Encrypted Communication Demonstration:")
        print("=" * 40)
        
        # Sample bot command
        original_command = {
            "command": "system_info",
            "target": "localhost",
            "timestamp": datetime.now().isoformat()
        }
        
        print("1. Original Command:")
        print(f"   {original_command}")
        
        # Encrypt the command
        encrypted_command = self._encrypt_message(str(original_command))
        print(f"\n2. Encrypted Command:")
        print(f"   {encrypted_command}")
        
        # Decrypt the command
        decrypted_command = self._decrypt_message(encrypted_command)
        print(f"\n3. Decrypted Command:")
        print(f"   {decrypted_command}")
        
        # Demonstrate key rotation
        print("\n4. Key Rotation Simulation:")
        for i in range(3):
            new_key = Fernet.generate_key()
            print(f"   Rotation {i+1}: {new_key.decode()}")
        
        print("✓ Encrypted communication techniques demonstrated")
        return True
    
    def _encrypt_message(self, message):
        """Encrypt a message for educational demonstration"""
        f = Fernet(self.encryption_key)
        encrypted = f.encrypt(message.encode())
        return encrypted.decode()
    
    def _decrypt_message(self, encrypted_message):
        """Decrypt a message for educational demonstration"""
        try:
            f = Fernet(self.encryption_key)
            decrypted = f.decrypt(encrypted_message.encode())
            return decrypted.decode()
        except Exception as e:
            return f"Decryption failed: {e}"
    
    def demonstrate_traffic_mimicking(self):
        """Demonstrate traffic mimicking techniques (simulation only)"""
        logger.info("DEMO: Traffic mimicking techniques")
        
        print("Traffic Mimicking Techniques:")
        print("=" * 40)
        
        # HTTP header mimicking
        print("1. HTTP Header Mimicking:")
        legitimate_headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
            "Cache-Control": "max-age=0"
        }
        
        for header, value in legitimate_headers.items():
            print(f"   {header}: {value[:50]}...")
        
        # Timing patterns
        print("\n2. Timing Pattern Mimicking:")
        normal_intervals = [300, 450, 380, 420, 350]  # Normal user activity intervals
        print("   Normal user activity intervals (seconds):")
        print(f"   {normal_intervals}")
        
        # Protocol mimicking
        print("\n3. Protocol Mimicking:")
        protocols = [
            "HTTPS traffic on port 443",
            "DNS queries for legitimate domains",
            "NTP time synchronization", 
            "Windows Update checks",
            "Certificate validation requests"
        ]
        
        for protocol in protocols:
            print(f"   - {protocol}")
        
        # Domain fronting simulation
        print("\n4. Domain Fronting Simulation:")
        fronting_domains = [
            "cdn.amazonaws.com",
            "ajax.googleapis.com", 
            "cdn.cloudflare.com",
            "fonts.gstatic.com"
        ]
        
        for domain in fronting_domains:
            print(f"   - Hide C2 behind: {domain}")
        
        print("✓ Traffic mimicking techniques demonstrated")
        return True
    
    def demonstrate_domain_generation_algorithm(self):
        """Demonstrate Domain Generation Algorithm (DGA) techniques"""
        logger.info("DEMO: Domain Generation Algorithm (DGA)")
        
        print("Domain Generation Algorithm Demonstration:")
        print("=" * 50)
        
        # Simple DGA based on date
        current_date = datetime.now()
        seed = f"{current_date.year}{current_date.month:02d}{current_date.day:02d}"
        
        print(f"1. Date-based DGA (seed: {seed}):")
        date_domains = self._generate_dga_domains_date(seed, 10)
        for i, domain in enumerate(date_domains, 1):
            print(f"   {i:2d}. {domain}")
        
        # Dictionary-based DGA
        print(f"\n2. Dictionary-based DGA:")
        dict_domains = self._generate_dga_domains_dict(10)
        for i, domain in enumerate(dict_domains, 1):
            print(f"   {i:2d}. {domain}")
        
        # Mathematical DGA
        print(f"\n3. Mathematical DGA:")
        math_domains = self._generate_dga_domains_math(12345, 10)
        for i, domain in enumerate(math_domains, 1):
            print(f"   {i:2d}. {domain}")
        
        # Show TLD rotation
        print(f"\n4. TLD Rotation:")
        tlds = ['.com', '.net', '.org', '.biz', '.info', '.cc', '.tk']
        base_domain = "example-generated-domain"
        for tld in tlds:
            print(f"   - {base_domain}{tld}")
        
        print("✓ Domain Generation Algorithm techniques demonstrated")
        return True
    
    def _generate_dga_domains_date(self, seed, count):
        """Generate DGA domains based on date seed"""
        domains = []
        for i in range(count):
            hash_input = f"{seed}{i}".encode()
            domain_hash = hashlib.md5(hash_input).hexdigest()[:12]
            domain = f"{domain_hash}.com"
            domains.append(domain)
        return domains
    
    def _generate_dga_domains_dict(self, count):
        """Generate DGA domains using dictionary words"""
        words1 = ['secure', 'update', 'system', 'network', 'service', 'data']
        words2 = ['check', 'sync', 'manager', 'helper', 'client', 'agent'] 
        tlds = ['.com', '.net', '.org']
        
        domains = []
        for i in range(count):
            word1 = random.choice(words1)
            word2 = random.choice(words2) 
            tld = random.choice(tlds)
            domain = f"{word1}-{word2}{tld}"
            domains.append(domain)
        return domains
    
    def _generate_dga_domains_math(self, seed, count):
        """Generate DGA domains using mathematical algorithms"""
        domains = []
        for i in range(count):
            # Simple mathematical transformation
            value = (seed + i * 1337) % 999999
            domain_name = f"d{value:06d}.com"
            domains.append(domain_name)
        return domains
    
    def demonstrate_anti_analysis_techniques(self):
        """Demonstrate anti-analysis and evasion techniques"""
        logger.info("DEMO: Anti-analysis techniques")
        
        print("Anti-Analysis Techniques:")
        print("=" * 30)
        
        # VM detection simulation
        print("1. VM Detection Techniques:")
        vm_indicators = [
            "Check for VM-specific processes (vmtoolsd.exe, vboxservice.exe)",
            "Detect VM-specific registry keys",
            "Check MAC address prefixes (00:0C:29, 08:00:27)",
            "Analyze system performance characteristics",
            "Check for VM-specific hardware strings"
        ]
        
        for indicator in vm_indicators:
            print(f"   - {indicator}")
        
        # Sandbox detection
        print("\n2. Sandbox Detection Techniques:")
        sandbox_checks = [
            "Check for analysis tools (Wireshark, Process Monitor)",
            "Detect short system uptime",
            "Look for lack of user activity",
            "Check for default usernames (administrator, user)",
            "Analyze system temperature sensors"
        ]
        
        for check in sandbox_checks:
            print(f"   - {check}")
        
        # Debugger detection  
        print("\n3. Debugger Detection:")
        debugger_checks = [
            "IsDebuggerPresent() API call",
            "Check for debugger processes",
            "PEB.BeingDebugged flag inspection", 
            "Timing-based detection",
            "Exception-based detection"
        ]
        
        for check in debugger_checks:
            print(f"   - {check}")
        
        # Environment checks
        print("\n4. Environment Analysis:")
        env_checks = self._perform_environment_analysis()
        for key, value in env_checks.items():
            print(f"   - {key}: {value}")
        
        print("✓ Anti-analysis techniques demonstrated")
        return True
    
    def _perform_environment_analysis(self):
        """Perform educational environment analysis"""
        analysis = {}
        
        try:
            # System information
            analysis['Platform'] = platform.system()
            analysis['CPU Count'] = psutil.cpu_count()
            analysis['Total Memory'] = f"{psutil.virtual_memory().total // (1024**3)} GB"
            analysis['Boot Time'] = datetime.fromtimestamp(psutil.boot_time()).strftime('%Y-%m-%d %H:%M:%S')
            
            # Process analysis
            processes = [p.info['name'] for p in psutil.process_iter(['name'])]
            analysis['Process Count'] = len(processes)
            analysis['Common Processes'] = len([p for p in processes if p in ['explorer.exe', 'chrome.exe', 'firefox.exe']])
            
        except Exception as e:
            analysis['Error'] = str(e)
        
        return analysis
    
    def get_stealth_summary(self):
        """Return educational summary of stealth techniques"""
        return {
            'process_masquerading': [
                'Name similarity attacks',
                'Process injection (DLL, hollowing)',
                'Thread execution hijacking',
                'Legitimate location hiding'
            ],
            'communication_stealth': [
                'AES-256 encryption',
                'Key rotation mechanisms', 
                'Certificate pinning',
                'Traffic obfuscation'
            ],
            'traffic_mimicking': [
                'HTTP header spoofing',
                'Normal timing patterns',
                'Protocol mimicking',
                'Domain fronting'
            ],
            'domain_generation': [
                'Date-based algorithms',
                'Dictionary-based generation',
                'Mathematical transformations',
                'TLD rotation'
            ],
            'anti_analysis': [
                'VM detection techniques',
                'Sandbox evasion methods',
                'Debugger detection',
                'Environment profiling'
            ]
        }
    
    def cleanup_demonstration(self):
        """Clean up stealth demonstration artifacts"""
        logger.info("Cleaning up stealth demonstration artifacts...")
        
        cleanup_actions = [
            "Clear temporary encryption keys",
            "Remove demonstration network artifacts", 
            "Clean up test domain queries",
            "Reset timing analysis data"
        ]
        
        for action in cleanup_actions:
            logger.info(f"CLEANUP: {action}")
        
        print("✓ Stealth demonstration cleanup completed")

if __name__ == "__main__":
    # Educational demonstration
    stealth = StealthTechniques()
    
    print("Starting Educational Stealth Techniques Demonstration...")
    print("=" * 60)
    
    # Demonstrate all stealth techniques
    stealth.demonstrate_process_masquerading()
    print()
    
    stealth.demonstrate_encrypted_communication()
    print()
    
    stealth.demonstrate_traffic_mimicking()
    print()
    
    stealth.demonstrate_domain_generation_algorithm()
    print()
    
    stealth.demonstrate_anti_analysis_techniques()
    print()
    
    # Show educational summary
    summary = stealth.get_stealth_summary()
    print("\n" + "="*60)
    print("EDUCATIONAL SUMMARY: STEALTH TECHNIQUES")
    print("="*60)
    
    for category, techniques in summary.items():
        print(f"\n{category.upper().replace('_', ' ')}:")
        for i, technique in enumerate(techniques, 1):
            print(f"  {i}. {technique}")
    
    # Cleanup
    stealth.cleanup_demonstration()