"""
Educational Botnet - Centralized Command & Control Server
WARNING: FOR EDUCATIONAL USE ONLY IN CONTROLLED ENVIRONMENTS
UNAUTHORIZED USE IS ILLEGAL

This module implements a centralized C2 server for educational demonstrations.
All operations are restricted to localhost and include comprehensive safety controls.
"""

import socket
import threading
import json
import time
import logging
from datetime import datetime, timedelta
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))

from utils import ConfigurationManager, EncryptionManager, MessageProtocol, SafetyController, EducationalLogger

logger = EducationalLogger("c2_server").get_logger()

class EducationalC2Server:
    def __init__(self, config_file="../config.yaml"):
        self.config = ConfigurationManager(config_file).config
        self.encryption = EncryptionManager()
        self.protocol = MessageProtocol(self.encryption)
        self.safety = SafetyController(self.config)
        
        # Server state
        self.running = False
        self.socket = None
        self.connected_bots = {}
        self.command_queue = []
        self.server_stats = {
            'start_time': None,
            'total_connections': 0,
            'active_bots': 0,
            'commands_sent': 0,
            'responses_received': 0
        }
        
        # Safety and educational controls
        self.max_runtime = timedelta(minutes=self.config.get('safety', {}).get('max_runtime_minutes', 30))
        self.educational_mode = self.config.get('education', {}).get('demonstration_mode', True)
        
        if self.educational_mode:
            self._show_educational_warning()
    
    def _show_educational_warning(self):
        """Display educational warning"""
        warning = """
        ═══════════════════════════════════════════════════════════════
        EDUCATIONAL WARNING: C2 SERVER DEMONSTRATION
        
        This is a command and control server for educational purposes only.
        It demonstrates botnet C2 mechanics in a safe, controlled environment.
        
        ⚠️  LOCALHOST ONLY - NO EXTERNAL CONNECTIONS
        ⚠️  TIME LIMITED OPERATION
        ⚠️  COMPREHENSIVE LOGGING FOR ANALYSIS
        ⚠️  EDUCATIONAL RESEARCH ONLY
        ═══════════════════════════════════════════════════════════════
        """
        print(warning)
        logger.warning("C2 Server started in educational demonstration mode")
    
    def start_server(self):
        """Start the C2 server with safety controls"""
        try:
            # Perform safety checks
            all_passed, safety_results = self.safety.perform_safety_checks()
            if not all_passed:
                logger.error("Safety checks failed. Server will not start.")
                return False
            
            # Create socket
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            
            host = self.config.get('server', {}).get('host', '127.0.0.1')
            port = self.config.get('server', {}).get('port', 8888)
            
            # Verify localhost only
            if host != '127.0.0.1':
                logger.error("Educational C2 server must bind to localhost only")
                return False
            
            self.socket.bind((host, port))
            self.socket.listen(self.config.get('server', {}).get('max_connections', 10))
            
            self.running = True
            self.server_stats['start_time'] = datetime.now()
            
            logger.info(f"Educational C2 Server started on {host}:{port}")
            print(f"✓ Educational C2 Server listening on {host}:{port}")
            print(f"✓ Educational mode: {self.educational_mode}")
            print(f"✓ Max runtime: {self.max_runtime}")
            
            # Start worker threads
            threading.Thread(target=self._accept_connections, daemon=True).start()
            threading.Thread(target=self._monitor_safety, daemon=True).start()
            threading.Thread(target=self._command_processor, daemon=True).start()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to start C2 server: {e}")
            return False
    
    def _accept_connections(self):
        """Accept incoming bot connections"""
        while self.running:
            try:
                client_socket, address = self.socket.accept()
                
                # Verify localhost connection only
                if address[0] != '127.0.0.1':
                    logger.warning(f"Non-localhost connection rejected: {address}")
                    client_socket.close()
                    continue
                
                self.server_stats['total_connections'] += 1
                logger.info(f"New bot connection from {address}")
                
                # Handle bot in separate thread
                bot_thread = threading.Thread(
                    target=self._handle_bot_connection,
                    args=(client_socket, address),
                    daemon=True
                )
                bot_thread.start()
                
            except Exception as e:
                if self.running:
                    logger.error(f"Error accepting connections: {e}")
    
    def _handle_bot_connection(self, client_socket, address):
        """Handle individual bot connection"""
        bot_id = None
        try:
            client_socket.settimeout(30)  # 30 second timeout
            
            # Wait for registration
            data = client_socket.recv(4096)
            if not data:
                return
            
            # Parse registration message
            try:
                message_data = json.loads(data.decode())
                message = self.protocol.parse_message(message_data)
                
                if message['type'] != 'register':
                    logger.warning(f"Expected registration from {address}, got {message['type']}")
                    return
                
                bot_id = message['data'].get('bot_id')
                if not bot_id:
                    logger.warning(f"No bot_id provided in registration from {address}")
                    return
                
                # Register bot
                self.connected_bots[bot_id] = {
                    'socket': client_socket,
                    'address': address,
                    'registered_at': datetime.now(),
                    'last_heartbeat': datetime.now(),
                    'commands_executed': 0,
                    'status': 'active'
                }
                
                self.server_stats['active_bots'] = len(self.connected_bots)
                logger.info(f"Bot registered: {bot_id} from {address}")
                
                # Send registration acknowledgment
                ack_message = self.protocol.create_message('response', {
                    'status': 'registered',
                    'bot_id': bot_id,
                    'server_time': datetime.now().isoformat(),
                    'educational_note': 'Welcome to educational botnet demonstration'
                })
                
                client_socket.send(json.dumps(ack_message).encode())
                
                # Handle ongoing communication
                self._handle_bot_communication(bot_id, client_socket)
                
            except json.JSONDecodeError:
                logger.warning(f"Invalid JSON received from {address}")
            except Exception as e:
                logger.error(f"Error processing registration from {address}: {e}")
                
        except Exception as e:
            logger.error(f"Error handling bot connection {address}: {e}")
        finally:
            # Clean up bot connection
            if bot_id and bot_id in self.connected_bots:
                del self.connected_bots[bot_id]
                self.server_stats['active_bots'] = len(self.connected_bots)
                logger.info(f"Bot disconnected: {bot_id}")
            
            try:
                client_socket.close()
            except:
                pass
    
    def _handle_bot_communication(self, bot_id, client_socket):
        """Handle ongoing communication with registered bot"""
        while self.running and bot_id in self.connected_bots:
            try:
                # Set timeout for receiving data
                client_socket.settimeout(10)
                data = client_socket.recv(4096)
                
                if not data:
                    break
                
                # Parse message
                message_data = json.loads(data.decode())
                message = self.protocol.parse_message(message_data)
                
                # Update last heartbeat
                self.connected_bots[bot_id]['last_heartbeat'] = datetime.now()
                
                # Process message based on type
                if message['type'] == 'heartbeat':
                    self._process_heartbeat(bot_id, message)
                elif message['type'] == 'response':
                    self._process_command_response(bot_id, message)
                else:
                    logger.warning(f"Unexpected message type from {bot_id}: {message['type']}")
                
            except socket.timeout:
                # Check if bot is still responsive
                if self._is_bot_stale(bot_id):
                    logger.warning(f"Bot {bot_id} appears unresponsive, disconnecting")
                    break
            except Exception as e:
                logger.error(f"Error in communication with {bot_id}: {e}")
                break
    
    def _process_heartbeat(self, bot_id, message):
        """Process heartbeat from bot"""
        bot_data = message['data']
        logger.debug(f"Heartbeat received from {bot_id}: {bot_data.get('status', 'unknown')}")
        
        # Update bot status
        if bot_id in self.connected_bots:
            self.connected_bots[bot_id]['status'] = bot_data.get('status', 'unknown')
    
    def _process_command_response(self, bot_id, message):
        """Process command response from bot"""
        self.server_stats['responses_received'] += 1
        self.connected_bots[bot_id]['commands_executed'] += 1
        
        response_data = message['data']
        logger.info(f"Command response from {bot_id}: {response_data.get('command', 'unknown')} - "
                   f"Success: {response_data.get('success', False)}")
    
    def _is_bot_stale(self, bot_id):
        """Check if bot connection is stale"""
        if bot_id not in self.connected_bots:
            return True
        
        last_heartbeat = self.connected_bots[bot_id]['last_heartbeat']
        stale_threshold = timedelta(minutes=5)  # 5 minutes without heartbeat
        
        return datetime.now() - last_heartbeat > stale_threshold
    
    def send_command_to_bot(self, bot_id, command_type, parameters=None):
        """Send command to specific bot"""
        if bot_id not in self.connected_bots:
            logger.warning(f"Cannot send command to unknown bot: {bot_id}")
            return False
        
        try:
            command_message = self.protocol.create_message('command', {
                'command': command_type,
                'parameters': parameters or {},
                'command_id': f"{bot_id}_{int(time.time())}",
                'educational_note': 'This is an educational command demonstration'
            })
            
            bot_socket = self.connected_bots[bot_id]['socket']
            bot_socket.send(json.dumps(command_message).encode())
            
            self.server_stats['commands_sent'] += 1
            logger.info(f"Command sent to {bot_id}: {command_type}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send command to {bot_id}: {e}")
            return False
    
    def broadcast_command(self, command_type, parameters=None):
        """Broadcast command to all connected bots"""
        successful_sends = 0
        
        for bot_id in list(self.connected_bots.keys()):
            if self.send_command_to_bot(bot_id, command_type, parameters):
                successful_sends += 1
        
        logger.info(f"Broadcast command '{command_type}' sent to {successful_sends} bots")
        return successful_sends
    
    def _command_processor(self):
        """Process queued commands"""
        while self.running:
            try:
                if self.command_queue:
                    command = self.command_queue.pop(0)
                    
                    if command['target'] == 'all':
                        self.broadcast_command(command['type'], command.get('parameters'))
                    else:
                        self.send_command_to_bot(command['target'], command['type'], command.get('parameters'))
                
                time.sleep(1)  # Process commands every second
                
            except Exception as e:
                logger.error(f"Error processing command queue: {e}")
    
    def queue_command(self, target, command_type, parameters=None):
        """Queue command for processing"""
        command = {
            'target': target,
            'type': command_type,
            'parameters': parameters,
            'queued_at': datetime.now().isoformat()
        }
        
        self.command_queue.append(command)
        logger.info(f"Command queued: {command_type} for {target}")
    
    def _monitor_safety(self):
        """Monitor safety controls"""
        while self.running:
            try:
                # Check runtime limits
                if datetime.now() - self.server_stats['start_time'] > self.max_runtime:
                    logger.warning("Maximum runtime exceeded, initiating shutdown")
                    self.stop_server()
                    break
                
                # Perform safety checks
                all_passed, checks = self.safety.perform_safety_checks()
                if not all_passed:
                    logger.warning("Safety checks failed during operation")
                    # Could trigger emergency shutdown based on severity
                
                # Clean up stale bots
                stale_bots = [bot_id for bot_id in self.connected_bots.keys() if self._is_bot_stale(bot_id)]
                for bot_id in stale_bots:
                    logger.info(f"Removing stale bot: {bot_id}")
                    del self.connected_bots[bot_id]
                
                self.server_stats['active_bots'] = len(self.connected_bots)
                
                time.sleep(30)  # Check every 30 seconds
                
            except Exception as e:
                logger.error(f"Error in safety monitoring: {e}")
    
    def get_server_status(self):
        """Get current server status"""
        runtime = datetime.now() - self.server_stats['start_time'] if self.server_stats['start_time'] else timedelta(0)
        
        return {
            'running': self.running,
            'runtime_seconds': runtime.total_seconds(),
            'max_runtime_seconds': self.max_runtime.total_seconds(),
            'stats': self.server_stats.copy(),
            'connected_bots': len(self.connected_bots),
            'bot_details': {
                bot_id: {
                    'address': str(bot_data['address']),
                    'registered_at': bot_data['registered_at'].isoformat(),
                    'last_heartbeat': bot_data['last_heartbeat'].isoformat(),
                    'commands_executed': bot_data['commands_executed'],
                    'status': bot_data['status']
                }
                for bot_id, bot_data in self.connected_bots.items()
            },
            'educational_mode': self.educational_mode
        }
    
    def stop_server(self):
        """Stop the C2 server"""
        logger.info("Stopping Educational C2 Server...")
        self.running = False
        
        # Disconnect all bots
        for bot_id, bot_data in self.connected_bots.items():
            try:
                # Send shutdown notification
                shutdown_message = self.protocol.create_message('command', {
                    'command': 'shutdown',
                    'reason': 'Server shutdown',
                    'educational_note': 'Educational demonstration ended'
                })
                bot_data['socket'].send(json.dumps(shutdown_message).encode())
                bot_data['socket'].close()
            except:
                pass
        
        # Close server socket
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
        
        logger.info("Educational C2 Server stopped")
        print("✓ Educational C2 Server stopped safely")

if __name__ == "__main__":
    # Interactive C2 server demonstration
    server = EducationalC2Server()
    
    if not server.start_server():
        print("Failed to start C2 server")
        sys.exit(1)
    
    print("\nEducational C2 Server Commands:")
    print("  status    - Show server status")
    print("  command   - Send command to bot(s)")
    print("  broadcast - Broadcast command to all bots")
    print("  stop      - Stop server")
    print("  help      - Show this help")
    
    try:
        while server.running:
            cmd = input("\nC2> ").strip().lower()
            
            if cmd == 'status':
                status = server.get_server_status()
                print(f"Server Status: {'Running' if status['running'] else 'Stopped'}")
                print(f"Runtime: {status['runtime_seconds']:.1f}s / {status['max_runtime_seconds']:.0f}s")
                print(f"Connected Bots: {status['connected_bots']}")
                print(f"Commands Sent: {status['stats']['commands_sent']}")
                print(f"Responses Received: {status['stats']['responses_received']}")
                
            elif cmd == 'command':
                if not server.connected_bots:
                    print("No bots connected")
                    continue
                    
                print("Available bots:", list(server.connected_bots.keys()))
                bot_id = input("Bot ID: ").strip()
                command_type = input("Command type: ").strip()
                
                if bot_id and command_type:
                    server.send_command_to_bot(bot_id, command_type)
                    
            elif cmd == 'broadcast':
                command_type = input("Command type to broadcast: ").strip()
                if command_type:
                    sent = server.broadcast_command(command_type)
                    print(f"Command broadcast to {sent} bots")
                    
            elif cmd == 'stop':
                break
                
            elif cmd == 'help':
                print("\nEducational C2 Server Commands:")
                print("  status    - Show server status")  
                print("  command   - Send command to bot(s)")
                print("  broadcast - Broadcast command to all bots")
                print("  stop      - Stop server")
                print("  help      - Show this help")
                
            else:
                print("Unknown command. Type 'help' for available commands.")
                
    except KeyboardInterrupt:
        print("\nShutdown requested...")
    
    finally:
        server.stop_server()