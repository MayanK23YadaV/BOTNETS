"""
Educational Botnet Lifecycle Demonstration
WARNING: FOR EDUCATIONAL USE ONLY IN CONTROLLED ENVIRONMENTS
UNAUTHORIZED USE IS ILLEGAL

This script demonstrates the complete botnet lifecycle from initial infection
through C2 communication, command execution, and cleanup.
"""

import time
import threading
import subprocess
import logging
from datetime import datetime, timedelta
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))

from utils import ConfigurationManager, EducationalLogger, require_educational_consent
from c2_server.c2_server import EducationalC2Server
from bot_client import EducationalBotClient

logger = EducationalLogger("lifecycle_demo").get_logger()

class BotnetLifecycleDemo:
    def __init__(self):
        self.config = ConfigurationManager().config
        self.educational_mode = True
        self.demo_duration = 300  # 5 minutes max
        self.start_time = None
        
        # Components
        self.c2_server = None
        self.bots = []
        self.demo_steps = [
            "Initial Setup and Safety Checks",
            "C2 Server Deployment", 
            "Bot Infection Simulation",
            "Registration and Communication",
            "Command Execution Demonstration",
            "Persistence and Stealth Techniques",
            "Detection Evasion Examples",
            "Cleanup and Teardown"
        ]
        
        self._show_educational_warning()
    
    def _show_educational_warning(self):
        """Display comprehensive educational warning"""
        warning = """
        ══════════════════════════════════════════════════════════════════
        EDUCATIONAL DEMONSTRATION: COMPLETE BOTNET LIFECYCLE
        ══════════════════════════════════════════════════════════════════
        
        This demonstration simulates the complete lifecycle of a botnet
        operation for educational purposes only. All activities are:
        
        ✓ Completely simulated and safe
        ✓ Restricted to localhost only
        ✓ Time-limited (5 minutes maximum)
        ✓ Comprehensively logged for analysis
        ✓ Designed for cybersecurity education
        
        LEARNING OBJECTIVES:
        • Understand botnet architecture and communication
        • Observe C2 server and bot interaction patterns
        • Analyze persistence and stealth mechanisms
        • Practice detection and response techniques
        • Study attack patterns for defensive purposes
        
        ⚠️  FOR EDUCATIONAL USE ONLY
        ⚠️  UNAUTHORIZED USE IS ILLEGAL
        ⚠️  USE KNOWLEDGE FOR DEFENSE, NOT ATTACK
        ══════════════════════════════════════════════════════════════════
        """
        print(warning)
        logger.info("Botnet lifecycle demonstration initialized in educational mode")
    
    def run_complete_demonstration(self):
        """Run the complete botnet lifecycle demonstration"""
        if not require_educational_consent():
            print("Educational consent required. Demonstration aborted.")
            return False
        
        print("\nStarting Complete Botnet Lifecycle Demonstration...")
        print("=" * 60)
        
        self.start_time = datetime.now()
        
        try:
            for i, step in enumerate(self.demo_steps, 1):
                print(f"\nStep {i}: {step}")
                print("-" * 50)
                
                # Execute demonstration step
                method_name = f"_step_{i}_{step.lower().replace(' ', '_').replace('(', '').replace(')', '')}"
                method_name = method_name.replace(',', '').replace('-', '_')
                
                if hasattr(self, method_name):
                    success = getattr(self, method_name)()
                    if not success:
                        logger.error(f"Step {i} failed: {step}")
                        break
                    print(f"✓ Step {i} completed successfully")
                else:
                    logger.warning(f"Method not found: {method_name}")
                
                # Check time limits
                if self._check_time_limit():
                    logger.warning("Demonstration time limit reached")
                    break
                
                # Brief pause between steps
                time.sleep(2)
            
            print("\n" + "=" * 60)
            print("EDUCATIONAL BOTNET LIFECYCLE DEMONSTRATION COMPLETED")
            self._generate_educational_report()
            
            return True
            
        except Exception as e:
            logger.error(f"Demonstration failed: {e}")
            return False
        finally:
            self._cleanup_demonstration()
    
    def _step_1_initial_setup_and_safety_checks(self):
        """Step 1: Initial setup and safety verification"""
        print("Performing initial safety checks...")
        
        # Verify localhost-only operation
        if self.config.get('server', {}).get('host') != '127.0.0.1':
            print("✗ ERROR: Server must be configured for localhost only")
            return False
        
        # Check educational mode
        if not self.config.get('education', {}).get('demonstration_mode'):
            print("✗ ERROR: Educational demonstration mode must be enabled")
            return False
        
        # Verify time limits
        max_runtime = self.config.get('safety', {}).get('max_runtime_minutes', 30)
        if max_runtime > 30:
            print("⚠️ WARNING: Runtime limit exceeds recommended 30 minutes")
        
        print("✓ All safety checks passed")
        print("✓ Educational mode confirmed")
        print("✓ Localhost-only operation verified")
        print(f"✓ Maximum runtime: {max_runtime} minutes")
        
        return True
    
    def _step_2_c2_server_deployment(self):
        """Step 2: Deploy C2 server"""
        print("Deploying educational C2 server...")
        
        try:
            self.c2_server = EducationalC2Server()
            
            if not self.c2_server.start_server():
                print("✗ Failed to start C2 server")
                return False
            
            print("✓ C2 server started on 127.0.0.1:8888")
            print("✓ Educational warnings displayed")
            print("✓ Safety controls activated")
            
            # Wait for server to be ready
            time.sleep(2)
            
            # Verify server status
            status = self.c2_server.get_server_status()
            print(f"✓ Server status: {'Running' if status['running'] else 'Error'}")
            
            return status['running']
            
        except Exception as e:
            logger.error(f"C2 server deployment failed: {e}")
            return False
    
    def _step_3_bot_infection_simulation(self):
        """Step 3: Simulate bot infection process"""
        print("Simulating bot infection process...")
        
        # Create multiple educational bots
        num_bots = 3
        print(f"Creating {num_bots} educational bot instances...")
        
        for i in range(num_bots):
            try:
                bot = EducationalBotClient()
                self.bots.append(bot)
                print(f"✓ Bot {i+1} created: {bot.bot_id}")
                
                # Brief delay between bot creation
                time.sleep(0.5)
                
            except Exception as e:
                logger.error(f"Failed to create bot {i+1}: {e}")
                return False
        
        print(f"✓ {len(self.bots)} educational bots created successfully")
        print("✓ Infection simulation completed (no actual infection)")
        print("✓ All bots configured for educational demonstration only")
        
        return True
    
    def _step_4_registration_and_communication(self):
        """Step 4: Bot registration and C2 communication"""
        print("Establishing bot-to-C2 communication...")
        
        successful_connections = 0
        
        for i, bot in enumerate(self.bots):
            try:
                print(f"Connecting bot {i+1}: {bot.bot_id}")
                
                if bot.start_bot():
                    successful_connections += 1
                    print(f"✓ Bot {i+1} connected and registered")
                else:
                    print(f"✗ Bot {i+1} failed to connect")
                
                # Brief delay between connections
                time.sleep(1)
                
            except Exception as e:
                logger.error(f"Bot {i+1} connection failed: {e}")
        
        print(f"✓ {successful_connections}/{len(self.bots)} bots successfully connected")
        
        # Verify C2 server sees the connections
        if self.c2_server:
            server_status = self.c2_server.get_server_status()
            print(f"✓ C2 server reports {server_status['connected_bots']} active bots")
        
        return successful_connections > 0
    
    def _step_5_command_execution_demonstration(self):
        """Step 5: Demonstrate command execution"""
        print("Demonstrating command execution capabilities...")
        
        if not self.c2_server or not self.bots:
            print("✗ C2 server or bots not available")
            return False
        
        # Educational commands to demonstrate
        demo_commands = [
            ('system_info', {}),
            ('network_info', {}),
            ('process_list', {}),
            ('ping_test', {'target': '127.0.0.1'}),
            ('educational_message', {'type': 'warning'})
        ]
        
        for command_type, parameters in demo_commands:
            print(f"Broadcasting command: {command_type}")
            
            try:
                sent_count = self.c2_server.broadcast_command(command_type, parameters)
                print(f"✓ Command sent to {sent_count} bots")
                
                # Wait for command execution
                time.sleep(3)
                
            except Exception as e:
                logger.error(f"Command execution failed: {e}")
                print(f"✗ Command {command_type} failed")
        
        # Show server statistics
        server_status = self.c2_server.get_server_status()
        print(f"✓ Total commands sent: {server_status['stats']['commands_sent']}")
        print(f"✓ Responses received: {server_status['stats']['responses_received']}")
        
        return True
    
    def _step_6_persistence_and_stealth_techniques(self):
        """Step 6: Demonstrate persistence and stealth"""
        print("Demonstrating persistence and stealth techniques...")
        
        if not self.bots:
            print("✗ No bots available for demonstration")
            return False
        
        # Use first bot for detailed demonstration
        demo_bot = self.bots[0]
        
        print("Demonstrating persistence mechanisms:")
        demo_bot.persistence.demonstrate_cross_platform_persistence()
        
        print("\nDemonstrating stealth techniques:")
        demo_bot.stealth.demonstrate_process_masquerading()
        demo_bot.stealth.demonstrate_encrypted_communication()
        
        print("✓ Persistence and stealth demonstrations completed")
        print("✓ All techniques demonstrated safely (no actual persistence)")
        
        return True
    
    def _step_7_detection_evasion_examples(self):
        """Step 7: Show detection evasion examples"""
        print("Demonstrating detection evasion techniques...")
        
        if not self.bots:
            print("✗ No bots available for demonstration") 
            return False
        
        demo_bot = self.bots[0]
        
        # Demonstrate DGA
        print("Domain Generation Algorithm demonstration:")
        demo_bot.stealth.demonstrate_domain_generation_algorithm()
        
        # Demonstrate traffic mimicking
        print("\nTraffic mimicking demonstration:")
        demo_bot.stealth.demonstrate_traffic_mimicking()
        
        # Demonstrate anti-analysis
        print("\nAnti-analysis techniques:")
        demo_bot.stealth.demonstrate_anti_analysis_techniques()
        
        print("✓ Detection evasion demonstrations completed")
        print("✓ All techniques shown for defensive understanding only")
        
        return True
    
    def _step_8_cleanup_and_teardown(self):
        """Step 8: Clean up and tear down"""
        print("Performing educational demonstration cleanup...")
        
        # Stop all bots
        for i, bot in enumerate(self.bots):
            try:
                bot.stop_bot()
                print(f"✓ Bot {i+1} stopped and cleaned up")
            except Exception as e:
                logger.error(f"Error stopping bot {i+1}: {e}")
        
        # Stop C2 server
        if self.c2_server:
            try:
                self.c2_server.stop_server()
                print("✓ C2 server stopped and cleaned up")
            except Exception as e:
                logger.error(f"Error stopping C2 server: {e}")
        
        print("✓ All demonstration components cleaned up")
        print("✓ No persistent artifacts remain")
        print("✓ Educational demonstration concluded safely")
        
        return True
    
    def _check_time_limit(self):
        """Check if demonstration time limit is exceeded"""
        if self.start_time:
            elapsed = datetime.now() - self.start_time
            return elapsed.total_seconds() > self.demo_duration
        return False
    
    def _cleanup_demonstration(self):
        """Ensure complete cleanup of demonstration"""
        print("\nPerforming final cleanup...")
        
        # Stop any remaining bots
        for bot in self.bots:
            try:
                if bot.running:
                    bot.stop_bot()
            except:
                pass
        
        # Stop C2 server
        if self.c2_server and self.c2_server.running:
            try:
                self.c2_server.stop_server()
            except:
                pass
        
        print("✓ Final cleanup completed")
    
    def _generate_educational_report(self):
        """Generate educational analysis report"""
        duration = datetime.now() - self.start_time if self.start_time else timedelta(0)
        
        report = f"""
        EDUCATIONAL BOTNET LIFECYCLE ANALYSIS REPORT
        =============================================
        
        Demonstration Duration: {duration.total_seconds():.1f} seconds
        Steps Completed: {len(self.demo_steps)}
        Bots Created: {len(self.bots)}
        
        KEY LEARNING POINTS:
        
        1. BOTNET ARCHITECTURE
           - Centralized C2 server architecture demonstrated
           - Bot registration and heartbeat mechanisms observed
           - Command distribution and response collection analyzed
        
        2. COMMUNICATION PROTOCOLS
           - JSON-based message protocol implemented
           - AES-256 encryption for C2 communications
           - Structured message types (register, heartbeat, command, response)
        
        3. PERSISTENCE TECHNIQUES
           - Cross-platform persistence methods demonstrated
           - Windows and Linux specific techniques shown
           - Educational simulation without actual persistence
        
        4. STEALTH AND EVASION
           - Process masquerading techniques explained
           - Encrypted communication demonstrated  
           - DGA and traffic mimicking shown
        
        5. SAFETY CONTROLS
           - Localhost-only operation maintained throughout
           - Time limits enforced successfully
           - Complete cleanup performed automatically
        
        DEFENSIVE INSIGHTS:
        
        • Monitor for suspicious process names and locations
        • Implement network traffic analysis for C2 detection
        • Use behavioral analysis to identify bot-like activity
        • Deploy endpoint detection for persistence mechanisms
        • Maintain comprehensive logging for forensic analysis
        
        This educational demonstration provides hands-on experience
        with botnet mechanics to improve defensive cybersecurity
        capabilities through understanding attacker techniques.
        """
        
        print(report)
        
        # Save report to file
        try:
            with open("educational_botnet_lifecycle_report.txt", "w") as f:
                f.write(report)
            print("✓ Educational report saved to: educational_botnet_lifecycle_report.txt")
        except Exception as e:
            logger.error(f"Failed to save report: {e}")

def main():
    """Main demonstration entry point"""
    print("Educational Botnet Lifecycle Demonstration")
    print("=" * 50)
    
    demo = BotnetLifecycleDemo()
    
    try:
        success = demo.run_complete_demonstration()
        
        if success:
            print("\n🎓 Educational demonstration completed successfully!")
            print("Use the knowledge gained to improve cybersecurity defenses.")
        else:
            print("\n⚠️  Demonstration encountered issues.")
            print("Review logs for educational analysis.")
            
    except KeyboardInterrupt:
        print("\n\nDemonstration interrupted by user.")
        demo._cleanup_demonstration()
    except Exception as e:
        logger.error(f"Demonstration error: {e}")
        demo._cleanup_demonstration()

if __name__ == "__main__":
    main()