"""
🚀 Elite Web Hunter Logging System
Advanced logging with security and performance metrics
"""

import logging
import os
import sys
from datetime import datetime
from logging.handlers import RotatingFileHandler
import json

def setup_logger(name="elite_hunter", log_level=logging.INFO, log_dir="logs"):
    """Setup comprehensive logging system"""
    
    # Create logs directory
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    
    # Prevent duplicate handlers
    if logger.handlers:
        return logger
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        '%(asctime)s | %(name)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    simple_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)s | %(message)s',
        datefmt='%H:%M:%S'
    )
    
    # Console handler with colors
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(ColoredFormatter())
    
    # File handler for general logs
    log_file = os.path.join(log_dir, f"elite_hunter_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler = RotatingFileHandler(
        log_file, maxBytes=10*1024*1024, backupCount=5  # 10MB max, 5 backups
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(detailed_formatter)
    
    # Error file handler
    error_file = os.path.join(log_dir, f"errors_{datetime.now().strftime('%Y%m%d')}.log")
    error_handler = RotatingFileHandler(
        error_file, maxBytes=5*1024*1024, backupCount=3  # 5MB max, 3 backups
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(detailed_formatter)
    
    # JSON handler for structured logs
    json_file = os.path.join(log_dir, f"structured_{datetime.now().strftime('%Y%m%d')}.json")
    json_handler = JSONFileHandler(json_file)
    json_handler.setLevel(logging.INFO)
    
    # Add handlers to logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(json_handler)
    
    return logger

class ColoredFormatter(logging.Formatter):
    """Colored console formatter for better readability"""
    
    # Color codes
    COLORS = {
        'DEBUG': '\033[36m',     # Cyan
        'INFO': '\033[32m',      # Green
        'WARNING': '\033[33m',   # Yellow
        'ERROR': '\033[31m',     # Red
        'CRITICAL': '\033[35m',  # Magenta
        'RESET': '\033[0m',      # Reset
        'BOLD': '\033[1m'        # Bold
    }
    
    def format(self, record):
        # Add colors to level name
        level_color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
        record.levelname = f"{level_color}{record.levelname}{self.COLORS['RESET']}"
        
        # Format message with timestamp
        timestamp = datetime.fromtimestamp(record.created).strftime('%H:%M:%S')
        
        # Add emoji indicators
        emoji_map = {
            'DEBUG': '🔍',
            'INFO': '📋',
            'WARNING': '⚠️',
            'ERROR': '❌',
            'CRITICAL': '🚨'
        }
        
        emoji = emoji_map.get(record.levelname.strip('\033[0m\033[32m\033[33m\033[31m\033[35m'), '📋')
        
        return f"{emoji} {timestamp} | {record.levelname} | {record.getMessage()}"

class JSONFileHandler(logging.Handler):
    """Custom handler for structured JSON logging"""
    
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        
    def emit(self, record):
        try:
            log_entry = {
                'timestamp': datetime.fromtimestamp(record.created).isoformat(),
                'level': record.levelname,
                'logger': record.name,
                'module': record.module,
                'function': record.funcName,
                'line': record.lineno,
                'message': record.getMessage()
            }
            
            # Add extra fields if present
            if hasattr(record, 'target'):
                log_entry['target'] = record.target
            if hasattr(record, 'vulnerability_type'):
                log_entry['vulnerability_type'] = record.vulnerability_type
            if hasattr(record, 'severity'):
                log_entry['severity'] = record.severity
            
            with open(self.filename, 'a') as f:
                f.write(json.dumps(log_entry) + '\n')
                
        except Exception:
            self.handleError(record)

class SecurityLogger:
    """Specialized logger for security events"""
    
    def __init__(self, name="security"):
        self.logger = logging.getLogger(name)
        
    def log_target_start(self, target):
        """Log start of target scanning"""
        self.logger.info(f"🎯 Target scan started: {target}", extra={'target': target})
        
    def log_subdomain_found(self, subdomain, target):
        """Log subdomain discovery"""
        self.logger.info(f"🌐 Subdomain discovered: {subdomain}", 
                        extra={'target': target, 'subdomain': subdomain})
        
    def log_vulnerability_found(self, vuln_type, target, severity):
        """Log vulnerability discovery"""
        self.logger.warning(f"⚡ Vulnerability found: {vuln_type} on {target} [Severity: {severity}]",
                           extra={'target': target, 'vulnerability_type': vuln_type, 'severity': severity})
        
    def log_exploit_attempt(self, target, exploit_type, success):
        """Log exploit attempt"""
        status = "SUCCESS" if success else "FAILED"
        self.logger.info(f"🎭 Exploit attempt: {exploit_type} on {target} - {status}",
                        extra={'target': target, 'exploit_type': exploit_type, 'success': success})
        
    def log_scan_complete(self, target, duration, vulns_found):
        """Log scan completion"""
        self.logger.info(f"✅ Scan complete for {target} - Duration: {duration}s, Vulnerabilities: {vulns_found}",
                        extra={'target': target, 'duration': duration, 'vulnerabilities_count': vulns_found})

class PerformanceLogger:
    """Logger for performance metrics"""
    
    def __init__(self, name="performance"):
        self.logger = logging.getLogger(name)
        
    def log_phase_start(self, phase_name):
        """Log phase start"""
        self.logger.info(f"🚀 Phase started: {phase_name}", extra={'phase': phase_name, 'action': 'start'})
        
    def log_phase_complete(self, phase_name, duration):
        """Log phase completion"""
        self.logger.info(f"✅ Phase completed: {phase_name} in {duration:.2f}s", 
                        extra={'phase': phase_name, 'action': 'complete', 'duration': duration})
        
    def log_request_stats(self, total_requests, successful, failed):
        """Log request statistics"""
        self.logger.info(f"📊 Request stats - Total: {total_requests}, Success: {successful}, Failed: {failed}",
                        extra={'total_requests': total_requests, 'successful': successful, 'failed': failed})

# Global logger instances
elite_logger = setup_logger()
security_logger = SecurityLogger()
performance_logger = PerformanceLogger()

# Convenience functions
def log_info(message, **kwargs):
    """Log info message with extra data"""
    elite_logger.info(message, extra=kwargs)

def log_warning(message, **kwargs):
    """Log warning message with extra data"""
    elite_logger.warning(message, extra=kwargs)

def log_error(message, **kwargs):
    """Log error message with extra data"""
    elite_logger.error(message, extra=kwargs)

def log_debug(message, **kwargs):
    """Log debug message with extra data"""
    elite_logger.debug(message, extra=kwargs)
