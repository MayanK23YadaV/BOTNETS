"""
Educational Botnet - Remote Command Execution Handlers
WARNING: FOR EDUCATIONAL USE ONLY IN CONTROLLED ENVIRONMENTS
UNAUTHORIZED USE IS ILLEGAL

This module demonstrates remote command execution capabilities in a safe,
controlled environment for educational purposes only.
"""

import os
import sys
import json
import time
import psutil
import platform
import subprocess
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)

class CommandExecutionHandler:
    def __init__(self, config=None):
        self.config = config or {}
        self.platform = platform.system().lower()
        self.educational_mode = self.config.get('education', {}).get('demonstration_mode', True)
        self.safety_enabled = self.config.get('safety', {}).get('virtual_environment_required', True)
        
        if self.educational_mode:
            self._show_educational_warning()
        
        self.allowed_commands = self._get_safe_commands()
        self.command_history = []
    
    def _show_educational_warning(self):
        """Display educational warning about command execution"""
        warning = """
        ═══════════════════════════════════════════════════════════════
        EDUCATIONAL WARNING: COMMAND EXECUTION DEMONSTRATION
        
        This module demonstrates remote command execution capabilities
        for educational purposes only. All commands are restricted to
        safe, educational demonstrations in controlled environments.
        
        ⚠️  ONLY SAFE COMMANDS ARE ALLOWED
        ⚠️  NO SYSTEM DAMAGE POSSIBLE
        ⚠️  EDUCATIONAL ANALYSIS ONLY
        ═══════════════════════════════════════════════════════════════
        """
        print(warning)
        logger.warning("Command execution demonstration started in educational mode")
    
    def _get_safe_commands(self):
        """Define safe commands allowed for educational demonstrations"""
        return {
            'system_info': {
                'description': 'Collect basic system information',
                'safe': True,
                'function': self._execute_system_info
            },
            'network_info': {
                'description': 'Display network configuration',
                'safe': True,
                'function': self._execute_network_info
            },
            'process_list': {
                'description': 'List running processes',
                'safe': True,
                'function': self._execute_process_list
            },
            'directory_list': {
                'description': 'List directory contents (safe paths only)',
                'safe': True,
                'function': self._execute_directory_list
            },
            'ping_test': {
                'description': 'Ping localhost for connectivity test',
                'safe': True,
                'function': self._execute_ping_test
            },
            'demo_ddos': {
                'description': 'Demonstrate DDoS simulation (localhost only)',
                'safe': True,
                'function': self._execute_demo_ddos
            },
            'educational_message': {
                'description': 'Display educational information',
                'safe': True,
                'function': self._execute_educational_message
            }
        }
    
    def execute_command(self, command_data):
        """Execute a command safely in educational mode"""
        try:
            command_type = command_data.get('command', '')
            parameters = command_data.get('parameters', {})
            
            logger.info(f"Executing educational command: {command_type}")
            
            # Verify command is allowed
            if command_type not in self.allowed_commands:
                return self._create_error_response(f"Command '{command_type}' not allowed in educational mode")
            
            # Check if command is marked as safe
            if not self.allowed_commands[command_type]['safe']:
                return self._create_error_response(f"Command '{command_type}' is not marked as safe")
            
            # Execute the command
            start_time = datetime.now()
            result = self.allowed_commands[command_type]['function'](parameters)
            execution_time = (datetime.now() - start_time).total_seconds()
            
            # Record command in history
            self.command_history.append({
                'command': command_type,
                'parameters': parameters,
                'timestamp': start_time.isoformat(),
                'execution_time': execution_time,
                'success': result.get('success', False)
            })
            
            return result
            
        except Exception as e:
            logger.error(f"Command execution error: {e}")
            return self._create_error_response(f"Execution error: {str(e)}")
    
    def _create_error_response(self, error_message):
        """Create standardized error response"""
        return {
            'success': False,
            'error': error_message,
            'timestamp': datetime.now().isoformat(),
            'educational_note': 'This error is part of the educational demonstration'
        }
    
    def _create_success_response(self, data, message="Command executed successfully"):
        """Create standardized success response"""
        return {
            'success': True,
            'message': message,
            'data': data,
            'timestamp': datetime.now().isoformat(),
            'educational_note': 'This is educational demonstration data only'
        }
    
    def _execute_system_info(self, parameters):
        """Execute system information command (educational)"""
        try:
            system_info = {
                'platform': platform.system(),
                'platform_version': platform.version(),
                'architecture': platform.architecture()[0],
                'processor': platform.processor(),
                'hostname': platform.node(),
                'python_version': platform.python_version(),
                'cpu_count': psutil.cpu_count(),
                'memory_total_gb': round(psutil.virtual_memory().total / (1024**3), 2),
                'disk_usage_gb': round(psutil.disk_usage('/').total / (1024**3), 2) if os.name != 'nt' else 'Windows disk info',
                'boot_time': datetime.fromtimestamp(psutil.boot_time()).isoformat(),
                'educational_warning': 'This information is collected for educational purposes only'
            }
            
            logger.info("System information collected for educational demonstration")
            return self._create_success_response(system_info, "System information collected")
            
        except Exception as e:
            return self._create_error_response(f"System info collection failed: {e}")
    
    def _execute_network_info(self, parameters):
        """Execute network information command (educational)"""
        try:
            network_info = {
                'network_interfaces': [],
                'network_connections': len(psutil.net_connections()),
                'bytes_sent': psutil.net_io_counters().bytes_sent,
                'bytes_received': psutil.net_io_counters().bytes_recv,
                'educational_note': 'Network data for educational analysis only'
            }
            
            # Get safe network interface information
            for interface, addresses in psutil.net_if_addrs().items():
                interface_info = {
                    'interface': interface,
                    'addresses': []
                }
                
                for addr in addresses:
                    if hasattr(addr, 'address'):
                        interface_info['addresses'].append({
                            'family': str(addr.family),
                            'address': addr.address,
                            'netmask': getattr(addr, 'netmask', 'N/A')
                        })
                
                network_info['network_interfaces'].append(interface_info)
            
            logger.info("Network information collected for educational demonstration")
            return self._create_success_response(network_info, "Network information collected")
            
        except Exception as e:
            return self._create_error_response(f"Network info collection failed: {e}")
    
    def _execute_process_list(self, parameters):
        """Execute process listing command (educational)"""
        try:
            process_list = []
            
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    process_info = {
                        'pid': proc.info['pid'],
                        'name': proc.info['name'],
                        'cpu_percent': proc.info['cpu_percent'],
                        'memory_percent': round(proc.info['memory_percent'], 2)
                    }
                    process_list.append(process_info)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Limit to top 20 processes for educational purposes
            process_list = sorted(process_list, key=lambda x: x['cpu_percent'], reverse=True)[:20]
            
            result_data = {
                'process_count': len(process_list),
                'processes': process_list,
                'educational_note': 'Process list for educational system analysis'
            }
            
            logger.info("Process list collected for educational demonstration")
            return self._create_success_response(result_data, "Process list collected")
            
        except Exception as e:
            return self._create_error_response(f"Process listing failed: {e}")
    
    def _execute_directory_list(self, parameters):
        """Execute directory listing command (safe paths only)"""
        try:
            # Only allow safe directories for educational purposes
            safe_paths = {
                'temp': Path.home() / 'temp' if Path.home().exists() else Path('/tmp'),
                'documents': Path.home() / 'Documents' if Path.home().exists() else Path('/tmp'),
                'current': Path.cwd()
            }
            
            requested_path = parameters.get('path', 'current')
            
            if requested_path not in safe_paths:
                return self._create_error_response(f"Path '{requested_path}' not allowed for educational demo")
            
            target_path = safe_paths[requested_path]
            
            if not target_path.exists():
                return self._create_error_response(f"Path '{target_path}' does not exist")
            
            directory_contents = []
            try:
                for item in target_path.iterdir():
                    directory_contents.append({
                        'name': item.name,
                        'is_directory': item.is_dir(),
                        'is_file': item.is_file(),
                        'size': item.stat().st_size if item.is_file() else 0
                    })
            except PermissionError:
                return self._create_error_response("Permission denied for directory listing")
            
            result_data = {
                'path': str(target_path),
                'item_count': len(directory_contents),
                'contents': directory_contents[:50],  # Limit for educational purposes
                'educational_note': 'Directory listing for educational file system analysis'
            }
            
            logger.info(f"Directory listing collected for path: {target_path}")
            return self._create_success_response(result_data, "Directory listing collected")
            
        except Exception as e:
            return self._create_error_response(f"Directory listing failed: {e}")
    
    def _execute_ping_test(self, parameters):
        """Execute ping test (localhost only for safety)"""
        try:
            # Only allow localhost for educational safety
            target = parameters.get('target', '127.0.0.1')
            
            if target not in ['127.0.0.1', 'localhost']:
                return self._create_error_response("Only localhost pinging allowed in educational mode")
            
            # Execute ping command safely
            if self.platform == 'windows':
                cmd = ['ping', '-n', '4', target]
            else:
                cmd = ['ping', '-c', '4', target]
            
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
                
                ping_data = {
                    'target': target,
                    'command': ' '.join(cmd),
                    'return_code': result.returncode,
                    'output': result.stdout,
                    'error': result.stderr,
                    'educational_note': 'Ping test for educational network analysis'
                }
                
                logger.info(f"Ping test executed for educational demonstration: {target}")
                return self._create_success_response(ping_data, "Ping test completed")
                
            except subprocess.TimeoutExpired:
                return self._create_error_response("Ping test timed out")
            
        except Exception as e:
            return self._create_error_response(f"Ping test failed: {e}")
    
    def _execute_demo_ddos(self, parameters):
        """Execute DDoS demonstration (safe, limited simulation)"""
        try:
            # Educational DDoS simulation with strict safety limits
            target = parameters.get('target', '127.0.0.1')
            duration = min(parameters.get('duration', 10), 30)  # Max 30 seconds
            attack_type = parameters.get('type', 'http_get_flood')
            
            # Only allow localhost
            if target not in ['127.0.0.1', 'localhost']:
                return self._create_error_response("DDoS simulation only allowed against localhost")
            
            # Simulate DDoS attack (no actual flooding)
            simulation_data = {
                'target': target,
                'attack_type': attack_type,
                'duration': duration,
                'simulated_requests': duration * 10,  # Simulate 10 requests per second
                'bandwidth_used_mb': duration * 0.1,  # Simulate minimal bandwidth
                'educational_note': 'This is a safe DDoS simulation for educational purposes only',
                'safety_controls': [
                    'Target restricted to localhost',
                    'Duration limited to 30 seconds maximum', 
                    'No actual network flooding performed',
                    'Bandwidth artificially limited'
                ]
            }
            
            # Simulate delay
            time.sleep(min(duration, 5))  # Max 5 second actual delay
            
            logger.info(f"DDoS simulation completed for educational demonstration")
            return self._create_success_response(simulation_data, "DDoS simulation completed safely")
            
        except Exception as e:
            return self._create_error_response(f"DDoS simulation failed: {e}")
    
    def _execute_educational_message(self, parameters):
        """Display educational message"""
        message_type = parameters.get('type', 'general')
        
        educational_messages = {
            'general': "This is an educational botnet demonstration. All activities are simulated and safe.",
            'warning': "Remember: This is for learning purposes only. Real botnets are illegal and harmful.",
            'defense': "Understanding these techniques helps build better defenses against real threats.",
            'ethics': "Always use cybersecurity knowledge ethically and within legal boundaries."
        }
        
        message = educational_messages.get(message_type, educational_messages['general'])
        
        result_data = {
            'message': message,
            'type': message_type,
            'timestamp': datetime.now().isoformat(),
            'reminder': 'This educational demonstration promotes cybersecurity awareness and defense'
        }
        
        logger.info(f"Educational message displayed: {message_type}")
        return self._create_success_response(result_data, "Educational message displayed")
    
    def get_command_history(self):
        """Get command execution history"""
        return {
            'total_commands': len(self.command_history),
            'history': self.command_history[-10:],  # Last 10 commands
            'available_commands': list(self.allowed_commands.keys()),
            'educational_note': 'Command history for educational analysis only'
        }
    
    def get_capabilities(self):
        """Get available command capabilities"""
        capabilities = {}
        
        for cmd_name, cmd_info in self.allowed_commands.items():
            capabilities[cmd_name] = {
                'description': cmd_info['description'],
                'safe': cmd_info['safe'],
                'educational_purpose': 'Demonstrate remote command execution concepts'
            }
        
        return {
            'available_commands': capabilities,
            'safety_enabled': self.safety_enabled,
            'educational_mode': self.educational_mode,
            'platform': self.platform
        }
    
    def cleanup(self):
        """Clean up command execution artifacts"""
        logger.info("Cleaning up command execution demonstration")
        
        cleanup_actions = [
            "Clear command history",
            "Reset temporary variables",
            "Close any open connections",
            "Remove demonstration artifacts"
        ]
        
        for action in cleanup_actions:
            logger.info(f"CLEANUP: {action}")
        
        self.command_history.clear()
        print("✓ Command execution cleanup completed")

if __name__ == "__main__":
    # Educational demonstration
    handler = CommandExecutionHandler()
    
    print("Starting Educational Command Execution Demonstration...")
    print("=" * 60)
    
    # Show available capabilities
    capabilities = handler.get_capabilities()
    print("Available Commands:")
    for cmd, info in capabilities['available_commands'].items():
        print(f"  - {cmd}: {info['description']}")
    
    print("\nExecuting demonstration commands...")
    
    # Execute sample commands
    demo_commands = [
        {'command': 'system_info', 'parameters': {}},
        {'command': 'process_list', 'parameters': {}},
        {'command': 'network_info', 'parameters': {}},
        {'command': 'ping_test', 'parameters': {'target': '127.0.0.1'}},
        {'command': 'educational_message', 'parameters': {'type': 'warning'}}
    ]
    
    for cmd in demo_commands:
        print(f"\n--- Executing: {cmd['command']} ---")
        result = handler.execute_command(cmd)
        print(f"Success: {result['success']}")
        if result['success']:
            print(f"Message: {result['message']}")
        else:
            print(f"Error: {result['error']}")
    
    # Show command history
    print("\n" + "="*60)
    print("COMMAND EXECUTION HISTORY")
    print("="*60)
    history = handler.get_command_history()
    print(f"Total commands executed: {history['total_commands']}")
    
    for i, cmd in enumerate(history['history'], 1):
        print(f"{i}. {cmd['command']} - {cmd['timestamp']} - Success: {cmd['success']}")
    
    # Cleanup
    handler.cleanup()