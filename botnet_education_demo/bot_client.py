"""
Educational Botnet - Bot Client
WARNING: FOR EDUCATIONAL USE ONLY IN CONTROLLED ENVIRONMENTS
UNAUTHORIZED USE IS ILLEGAL

This module implements a bot client for educational demonstrations.
All operations are restricted to safe, educational activities only.
"""

import socket
import threading
import json
import time
import uuid
import logging
from datetime import datetime, timedelta
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))

from utils import ConfigurationManager, EncryptionManager, MessageProtocol, SafetyController, EducationalLogger
from bot_modules.persistence import PersistenceMechanisms
from bot_modules.stealth import StealthTechniques  
from bot_modules.execution import CommandExecutionHandler

logger = EducationalLogger("bot_client").get_logger()

class EducationalBotClient:
    def __init__(self, config_file="../config.yaml"):
        self.config = ConfigurationManager(config_file).config
        self.encryption = EncryptionManager()
        self.protocol = MessageProtocol(self.encryption)
        self.safety = SafetyController(self.config)
        
        # Bot modules
        self.persistence = PersistenceMechanisms(self.config)
        self.stealth = StealthTechniques(self.config)
        self.command_handler = CommandExecutionHandler(self.config)
        
        # Bot state
        self.bot_id = f"edu_bot_{str(uuid.uuid4())[:8]}"
        self.running = False
        self.socket = None
        self.registered = False
        self.last_heartbeat = None
        
        # Safety controls
        self.max_runtime = timedelta(minutes=self.config.get('safety', {}).get('max_runtime_minutes', 30))
        self.start_time = datetime.now()
        self.educational_mode = self.config.get('education', {}).get('demonstration_mode', True)
        
        if self.educational_mode:
            self._show_educational_warning()
    
    def _show_educational_warning(self):
        """Display educational warning"""
        warning = """
        ═══════════════════════════════════════════════════════════════
        EDUCATIONAL WARNING: BOT CLIENT DEMONSTRATION
        
        This is a bot client for educational purposes only.
        It demonstrates botnet client behavior in a safe environment.
        
        ⚠️  LOCALHOST CONNECTIONS ONLY
        ⚠️  NO HARMFUL OPERATIONS POSSIBLE
        ⚠️  EDUCATIONAL ANALYSIS ONLY
        ⚠️  COMPREHENSIVE SAFETY CONTROLS
        ═══════════════════════════════════════════════════════════════
        """
        print(warning)
        logger.warning(f"Bot client {self.bot_id} started in educational mode")
    
    def start_bot(self):
        """Start the educational bot client"""
        try:
            # Perform safety checks
            all_passed, safety_results = self.safety.perform_safety_checks()
            if not all_passed:
                logger.error("Safety checks failed. Bot will not start.")
                return False
            
            # Connect to C2 server
            if not self._connect_to_c2():
                logger.error("Failed to connect to C2 server")
                return False
            
            # Register with C2
            if not self._register_with_c2():
                logger.error("Failed to register with C2 server")
                return False
            
            self.running = True
            logger.info(f"Educational bot {self.bot_id} started successfully")
            
            # Start worker threads
            threading.Thread(target=self._heartbeat_loop, daemon=True).start()
            threading.Thread(target=self._command_listener, daemon=True).start()
            threading.Thread(target=self._safety_monitor, daemon=True).start()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to start bot: {e}")
            return False
    
    def _connect_to_c2(self):
        """Connect to the C2 server"""
        try:
            host = self.config.get('server', {}).get('host', '127.0.0.1')
            port = self.config.get('server', {}).get('port', 8888)
            
            # Verify localhost only
            if host != '127.0.0.1':
                logger.error("Educational bot only connects to localhost")
                return False
            
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10)  # 10 second timeout
            self.socket.connect((host, port))
            
            logger.info(f"Connected to C2 server at {host}:{port}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to connect to C2 server: {e}")
            return False
    
    def _register_with_c2(self):
        """Register with the C2 server"""
        try:
            registration_data = {
                'bot_id': self.bot_id,
                'platform': self.stealth.platform,
                'version': '1.0-educational',
                'capabilities': list(self.command_handler.allowed_commands.keys()),
                'registered_at': datetime.now().isoformat(),
                'educational_note': 'This is an educational bot demonstration'
            }
            
            # Create registration message
            reg_message = self.protocol.create_message('register', registration_data)
            
            # Send registration
            self.socket.send(json.dumps(reg_message).encode())
            
            # Wait for acknowledgment
            response = self.socket.recv(4096)
            response_data = json.loads(response.decode())
            
            if response_data.get('encrypted', False):
                response_message = self.protocol.parse_message(response_data)
            else:
                response_message = json.loads(response_data['content'])
            
            if response_message['data'].get('status') == 'registered':
                self.registered = True
                logger.info(f"Bot {self.bot_id} registered successfully")
                return True
            else:
                logger.error("Registration rejected by C2 server")
                return False
                
        except Exception as e:
            logger.error(f"Registration failed: {e}")
            return False
    
    def _heartbeat_loop(self):
        """Send periodic heartbeats to C2 server"""
        heartbeat_interval = self.config.get('bot', {}).get('heartbeat_interval', 300)
        
        while self.running and self.registered:
            try:
                # Create heartbeat data
                heartbeat_data = {
                    'bot_id': self.bot_id,
                    'status': 'active',
                    'timestamp': datetime.now().isoformat(),
                    'uptime_seconds': (datetime.now() - self.start_time).total_seconds(),
                    'commands_executed': len(self.command_handler.command_history),
                    'educational_note': 'Heartbeat from educational bot'
                }
                
                # Create and send heartbeat message
                heartbeat_message = self.protocol.create_message('heartbeat', heartbeat_data)
                self.socket.send(json.dumps(heartbeat_message).encode())
                
                self.last_heartbeat = datetime.now()
                logger.debug(f"Heartbeat sent by {self.bot_id}")
                
                time.sleep(heartbeat_interval)
                
            except Exception as e:
                logger.error(f"Heartbeat failed: {e}")
                break
    
    def _command_listener(self):
        """Listen for commands from C2 server"""
        while self.running and self.registered:
            try:
                self.socket.settimeout(30)  # 30 second timeout
                data = self.socket.recv(4096)
                
                if not data:
                    logger.warning("No data received from C2, connection may be lost")
                    break
                
                # Parse command message
                message_data = json.loads(data.decode())
                command_message = self.protocol.parse_message(message_data)
                
                if command_message['type'] == 'command':
                    self._process_command(command_message)
                else:
                    logger.warning(f"Unexpected message type: {command_message['type']}")
                    
            except socket.timeout:
                logger.debug("Command listener timeout - continuing")
                continue
            except Exception as e:
                logger.error(f"Error in command listener: {e}")
                break
    
    def _process_command(self, command_message):
        """Process command from C2 server"""
        try:
            command_data = command_message['data']
            command_type = command_data.get('command')
            command_id = command_data.get('command_id')
            parameters = command_data.get('parameters', {})
            
            logger.info(f"Received command: {command_type}")
            
            # Handle special commands
            if command_type == 'shutdown':
                logger.info("Shutdown command received")
                self._shutdown_bot()
                return
            
            # Execute command through handler
            result = self.command_handler.execute_command({
                'command': command_type,
                'parameters': parameters
            })
            
            # Send response back to C2
            response_data = {
                'bot_id': self.bot_id,
                'command_id': command_id,
                'command': command_type,
                'success': result.get('success', False),
                'message': result.get('message', ''),
                'data': result.get('data', {}),
                'timestamp': datetime.now().isoformat(),
                'educational_note': 'Response from educational bot'
            }
            
            response_message = self.protocol.create_message('response', response_data)
            self.socket.send(json.dumps(response_message).encode())
            
            logger.info(f"Command response sent: {command_type} - Success: {result.get('success')}")
            
        except Exception as e:
            logger.error(f"Error processing command: {e}")
    
    def _safety_monitor(self):
        """Monitor safety controls"""
        while self.running:
            try:
                # Check runtime limits
                if datetime.now() - self.start_time > self.max_runtime:
                    logger.warning("Maximum runtime exceeded, shutting down")
                    self._shutdown_bot()
                    break
                
                # Perform safety checks
                all_passed, checks = self.safety.perform_safety_checks()
                if not all_passed:
                    logger.warning("Safety checks failed during operation")
                    # Could trigger shutdown based on severity
                
                # Check C2 connection
                if self.registered and self.last_heartbeat:
                    time_since_heartbeat = datetime.now() - self.last_heartbeat
                    if time_since_heartbeat > timedelta(minutes=10):
                        logger.warning("Haven't sent heartbeat in 10 minutes, connection may be lost")
                
                time.sleep(60)  # Check every minute
                
            except Exception as e:
                logger.error(f"Error in safety monitoring: {e}")
    
    def demonstrate_capabilities(self):
        """Demonstrate bot capabilities for educational purposes"""
        print("\nDemonstrating Educational Bot Capabilities...")
        print("=" * 50)
        
        # Demonstrate persistence techniques
        print("\n1. Persistence Mechanisms:")
        if self.stealth.platform == 'windows':
            self.persistence.demonstrate_windows_persistence()
        elif self.stealth.platform == 'linux':
            self.persistence.demonstrate_linux_persistence()
        
        self.persistence.demonstrate_cross_platform_persistence()
        
        # Demonstrate stealth techniques
        print("\n2. Stealth Techniques:")
        self.stealth.demonstrate_process_masquerading()
        self.stealth.demonstrate_encrypted_communication()
        self.stealth.demonstrate_domain_generation_algorithm()
        
        # Demonstrate command execution
        print("\n3. Command Execution:")
        capabilities = self.command_handler.get_capabilities()
        print("Available commands:")
        for cmd, info in capabilities['available_commands'].items():
            print(f"  - {cmd}: {info['description']}")
        
        print("\n✓ Educational capabilities demonstration completed")
    
    def get_bot_status(self):
        """Get current bot status"""
        uptime = datetime.now() - self.start_time
        
        return {
            'bot_id': self.bot_id,
            'running': self.running,
            'registered': self.registered,
            'uptime_seconds': uptime.total_seconds(),
            'max_runtime_seconds': self.max_runtime.total_seconds(),
            'last_heartbeat': self.last_heartbeat.isoformat() if self.last_heartbeat else None,
            'commands_executed': len(self.command_handler.command_history),
            'educational_mode': self.educational_mode,
            'platform': self.stealth.platform,
            'capabilities': list(self.command_handler.allowed_commands.keys())
        }
    
    def _shutdown_bot(self):
        """Shutdown the bot safely"""
        logger.info(f"Shutting down educational bot {self.bot_id}")
        self.running = False
        self.registered = False
        
        # Cleanup modules
        try:
            self.persistence.cleanup_demonstration()
            self.stealth.cleanup_demonstration() 
            self.command_handler.cleanup()
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")
        
        # Close socket connection
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
        
        logger.info(f"Educational bot {self.bot_id} shutdown complete")
        print(f"✓ Educational bot {self.bot_id} shutdown safely")
    
    def stop_bot(self):
        """Stop the bot (external call)"""
        self._shutdown_bot()

if __name__ == "__main__":
    # Interactive bot demonstration
    bot = EducationalBotClient()
    
    print(f"Educational Bot Client: {bot.bot_id}")
    print("Commands: start, status, demo, stop, help")
    
    try:
        while True:
            cmd = input(f"\n{bot.bot_id}> ").strip().lower()
            
            if cmd == 'start':
                if bot.running:
                    print("Bot is already running")
                else:
                    if bot.start_bot():
                        print("✓ Bot started successfully")
                    else:
                        print("✗ Failed to start bot")
                        
            elif cmd == 'status':
                status = bot.get_bot_status()
                print(f"Bot ID: {status['bot_id']}")
                print(f"Running: {status['running']}")
                print(f"Registered: {status['registered']}")
                print(f"Uptime: {status['uptime_seconds']:.1f}s")
                print(f"Commands Executed: {status['commands_executed']}")
                print(f"Platform: {status['platform']}")
                print(f"Capabilities: {len(status['capabilities'])}")
                
            elif cmd == 'demo':
                bot.demonstrate_capabilities()
                
            elif cmd == 'stop':
                bot.stop_bot()
                break
                
            elif cmd == 'help':
                print("\nEducational Bot Commands:")
                print("  start  - Start the bot and connect to C2")
                print("  status - Show bot status")
                print("  demo   - Demonstrate bot capabilities")
                print("  stop   - Stop the bot")
                print("  help   - Show this help")
                
            else:
                print("Unknown command. Type 'help' for available commands.")
                
    except KeyboardInterrupt:
        print("\nShutdown requested...")
    
    finally:
        if bot.running:
            bot.stop_bot()