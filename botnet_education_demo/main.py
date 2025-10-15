"""
Educational Botnet Simulation - Main Entry Point
WARNING: FOR EDUCATIONAL USE ONLY IN CONTROLLED ENVIRONMENTS
UNAUTHORIZED USE IS ILLEGAL

This is the main entry point for the educational botnet simulation framework.
It provides a menu-driven interface to launch various educational demonstrations.
"""

import sys
import time
import argparse
from pathlib import Path
from datetime import datetime

# Add project root to path
sys.path.append(str(Path(__file__).parent))

from utils import (
    ConfigurationManager, 
    EducationalLogger, 
    require_educational_consent,
    display_educational_summary
)

# Import demonstration modules
from c2_server.c2_server import EducationalC2Server
from bot_client import EducationalBotClient
from demos.botnet_lifecycle import BotnetLifecycleDemo
from demos.stealth_techniques import StealthTechniquesDemo
from demos.attack_simulation import AttackSimulationDemo

logger = EducationalLogger("main").get_logger()

def show_main_banner():
    """Display main application banner"""
    banner = """
    ══════════════════════════════════════════════════════════════════════
    EDUCATIONAL BOTNET SIMULATION FRAMEWORK
    ══════════════════════════════════════════════════════════════════════
    
    A comprehensive educational framework for understanding botnet mechanics,
    attack techniques, and defense strategies in a safe, controlled environment.
    
    🎓 EDUCATIONAL OBJECTIVES:
    • Understand botnet architecture and communication protocols
    • Analyze persistence and stealth techniques used by malware
    • Practice attack detection and mitigation strategies  
    • Develop cybersecurity defense capabilities through hands-on learning
    • Study real-world attack patterns in a safe environment
    
    ⚠️  IMPORTANT: FOR EDUCATIONAL USE ONLY
    ⚠️  ALL ACTIVITIES RESTRICTED TO LOCALHOST
    ⚠️  COMPREHENSIVE SAFETY CONTROLS ENABLED
    ⚠️  UNAUTHORIZED USE IS ILLEGAL
    
    This framework is designed for cybersecurity professionals, students,
    and researchers to safely study malicious techniques for defensive purposes.
    ══════════════════════════════════════════════════════════════════════
    """
    print(banner)

def show_main_menu():
    """Display main menu options"""
    menu = """
    EDUCATIONAL BOTNET SIMULATION - MAIN MENU
    =========================================
    
    DEMONSTRATION MODULES:
    1. Complete Botnet Lifecycle Demo    - Full end-to-end botnet simulation
    2. Stealth Techniques Analysis       - Malware evasion and hiding methods
    3. Attack Simulation Exercise        - Coordinated attack demonstrations
    
    INDIVIDUAL COMPONENTS:
    4. C2 Server                         - Command and control server
    5. Bot Client                        - Educational bot client
    
    UTILITIES:
    6. Configuration Check               - Verify safety settings
    7. Educational Summary               - Learning objectives overview
    8. System Requirements Check         - Verify environment setup
    
    HELP AND INFO:
    9. Help                              - Detailed usage instructions
    0. Exit                              - Exit application safely
    
    Enter your choice (0-9): """
    return input(menu).strip()

def run_configuration_check():
    """Run configuration safety check"""
    print("\nPerforming Configuration Safety Check...")
    print("=" * 50)
    
    try:
        config = ConfigurationManager()
        
        # Check critical safety settings
        safety_checks = [
            ("Server host binding", config.get('server.host') == '127.0.0.1', "Must bind to localhost only"),
            ("Educational mode", config.get('education.demonstration_mode', True), "Must be in demonstration mode"),
            ("Network isolation", config.get('safety.network_isolation', True), "Network isolation should be enabled"),
            ("Time limits", config.get('safety.max_runtime_minutes', 30) <= 60, "Runtime should be limited"),
            ("Show warnings", config.get('education.show_warnings', True), "Educational warnings should be enabled"),
            ("Require consent", config.get('education.require_consent', True), "User consent should be required")
        ]
        
        all_passed = True
        
        for check_name, result, description in safety_checks:
            status = "✓ PASS" if result else "✗ FAIL"
            print(f"{status} {check_name}: {description}")
            if not result:
                all_passed = False
        
        if all_passed:
            print("\n✓ All safety checks passed. Configuration is safe for educational use.")
        else:
            print("\n⚠️ Some safety checks failed. Please review configuration before proceeding.")
            
        return all_passed
        
    except Exception as e:
        print(f"✗ Configuration check failed: {e}")
        return False

def run_system_requirements_check():
    """Check system requirements"""
    print("\nChecking System Requirements...")
    print("=" * 40)
    
    try:
        import platform
        import psutil
        
        # System information
        print(f"Operating System: {platform.system()} {platform.version()}")
        print(f"Python Version: {platform.python_version()}")
        print(f"Architecture: {platform.architecture()[0]}")
        print(f"CPU Count: {psutil.cpu_count()}")
        print(f"Memory: {psutil.virtual_memory().total // (1024**3)} GB")
        
        # Check required imports
        print("\nChecking Python Dependencies:")
        
        required_modules = [
            ('cryptography', 'Encryption and cryptographic functions'),
            ('psutil', 'System and process monitoring'),
            ('yaml', 'Configuration file parsing'),
            ('socket', 'Network communication (built-in)'),
            ('threading', 'Multi-threaded operations (built-in)'),
            ('json', 'JSON message parsing (built-in)')
        ]
        
        all_available = True
        
        for module_name, description in required_modules:
            try:
                __import__(module_name)
                print(f"✓ {module_name}: {description}")
            except ImportError:
                print(f"✗ {module_name}: {description} - NOT AVAILABLE")
                all_available = False
        
        if all_available:
            print("\n✓ All system requirements satisfied.")
        else:
            print("\n⚠️ Some dependencies are missing. Please install required packages.")
            print("Run: pip install -r requirements.txt")
            
        return all_available
        
    except Exception as e:
        print(f"✗ System check failed: {e}")
        return False

def show_help():
    """Show detailed help information"""
    help_text = """
    EDUCATIONAL BOTNET SIMULATION FRAMEWORK - HELP
    ==============================================
    
    GETTING STARTED:
    
    1. First Time Setup:
       • Run "System Requirements Check" to verify your environment
       • Run "Configuration Check" to ensure safe settings
       • Review the educational summary to understand learning objectives
    
    2. Choose a Demonstration:
       • Complete Lifecycle Demo: Best for comprehensive understanding
       • Stealth Techniques: Focus on evasion and detection methods
       • Attack Simulation: Study coordinated attack patterns
    
    3. Individual Components:
       • C2 Server: Study command and control server architecture
       • Bot Client: Understand bot behavior and communication
    
    SAFETY FEATURES:
    
    • All operations restricted to localhost (127.0.0.1) only
    • Time limits prevent long-running processes
    • Resource usage monitoring and limits
    • Comprehensive logging for educational analysis
    • Emergency stop functionality in all modules
    • Automatic cleanup of demonstration artifacts
    
    EDUCATIONAL OBJECTIVES:
    
    • Understanding botnet architecture and C2 communication
    • Learning persistence and stealth techniques used by malware
    • Practicing attack detection and mitigation strategies
    • Developing incident response and forensic analysis skills
    • Building better cybersecurity defenses through threat understanding
    
    LEGAL AND ETHICAL CONSIDERATIONS:
    
    • This framework is for EDUCATIONAL PURPOSES ONLY
    • All techniques must be used in controlled environments
    • Knowledge should be applied for defensive purposes only
    • Unauthorized use against systems you don't own is ILLEGAL
    • Respect privacy and follow responsible disclosure practices
    
    TROUBLESHOOTING:
    
    • If demos fail to start: Check configuration and system requirements
    • If network errors occur: Verify localhost binding and firewall settings
    • If permission errors occur: Run as regular user, not administrator
    • For other issues: Check log files for detailed error information
    
    GETTING MORE HELP:
    
    • Review log files in the project directory
    • Check configuration settings in config.yaml
    • Ensure virtual environment or container usage for safety
    • Consult cybersecurity education resources and documentation
    
    Remember: The goal is to understand attackers to defend better!
    """
    print(help_text)

def main():
    """Main application entry point"""
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Educational Botnet Simulation Framework')
    parser.add_argument('--demo', choices=['lifecycle', 'stealth', 'attack'], 
                       help='Run specific demo directly')
    parser.add_argument('--component', choices=['c2', 'bot'],
                       help='Run specific component directly')
    parser.add_argument('--config-check', action='store_true',
                       help='Run configuration check and exit')
    parser.add_argument('--system-check', action='store_true', 
                       help='Run system requirements check and exit')
    parser.add_argument('--no-banner', action='store_true',
                       help='Skip banner display')
    
    args = parser.parse_args()
    
    # Handle direct command line options
    if args.config_check:
        return run_configuration_check()
    
    if args.system_check:
        return run_system_requirements_check()
    
    # Show banner unless skipped
    if not args.no_banner:
        show_main_banner()
    
    # Handle direct demo/component launch
    if args.demo:
        if not require_educational_consent():
            print("Educational consent required. Exiting.")
            return False
            
        if args.demo == 'lifecycle':
            demo = BotnetLifecycleDemo()
            return demo.run_complete_demonstration()
        elif args.demo == 'stealth':
            demo = StealthTechniquesDemo()
            return demo.run_stealth_demonstration()  
        elif args.demo == 'attack':
            demo = AttackSimulationDemo()
            return demo.run_attack_simulation()
    
    if args.component:
        if args.component == 'c2':
            server = EducationalC2Server()
            server.start_server()
            return True
        elif args.component == 'bot':
            bot = EducationalBotClient()
            bot.start_bot()
            return True
    
    # Interactive menu mode
    try:
        while True:
            choice = show_main_menu()
            
            if choice == '1':
                # Complete Botnet Lifecycle Demo
                demo = BotnetLifecycleDemo()
                demo.run_complete_demonstration()
                
            elif choice == '2':
                # Stealth Techniques Analysis
                demo = StealthTechniquesDemo()
                demo.run_stealth_demonstration()
                
            elif choice == '3':
                # Attack Simulation Exercise
                demo = AttackSimulationDemo()
                demo.run_attack_simulation()
                
            elif choice == '4':
                # C2 Server
                print("\nStarting Educational C2 Server...")
                server = EducationalC2Server()
                if server.start_server():
                    print("Press Ctrl+C to stop the server")
                    try:
                        while server.running:
                            time.sleep(1)
                    except KeyboardInterrupt:
                        server.stop_server()
                
            elif choice == '5':
                # Bot Client
                print("\nStarting Educational Bot Client...")
                bot = EducationalBotClient()
                if bot.start_bot():
                    print("Press Ctrl+C to stop the bot")
                    try:
                        while bot.running:
                            time.sleep(1)
                    except KeyboardInterrupt:
                        bot.stop_bot()
                
            elif choice == '6':
                # Configuration Check
                run_configuration_check()
                
            elif choice == '7':
                # Educational Summary
                display_educational_summary()
                
            elif choice == '8':
                # System Requirements Check
                run_system_requirements_check()
                
            elif choice == '9':
                # Help
                show_help()
                
            elif choice == '0':
                # Exit
                print("\nExiting Educational Botnet Simulation Framework.")
                print("Thank you for using responsible cybersecurity education!")
                break
                
            else:
                print("\nInvalid choice. Please enter a number from 0-9.")
            
            # Pause before showing menu again
            input("\nPress Enter to continue...")
            
    except KeyboardInterrupt:
        print("\n\nApplication interrupted. Exiting safely...")
        return True
    except Exception as e:
        logger.error(f"Application error: {e}")
        print(f"\nUnexpected error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)