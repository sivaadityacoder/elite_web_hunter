"""
🚀 Elite Web Hunter Configuration Management
"""

import json
import os
from typing import Dict, Any

class Config:
    """Configuration management for Elite Web Hunter"""
    
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self._load_config()
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        
        default_config = {
            "general": {
                "max_threads": 50,
                "timeout": 30,
                "user_agent": "Elite-Web-Hunter/2.0",
                "output_format": ["json", "html", "pdf"],
                "stealth_mode": True
            },
            "reconnaissance": {
                "subdomain_wordlist": "payloads/subdomains.txt",
                "dns_servers": ["8.8.8.8", "1.1.1.1", "208.67.222.222"],
                "port_scan_top": 1000,
                "service_detection": True,
                "screenshot_capture": True
            },
            "vulnerability_scanning": {
                "owasp_top_10": True,
                "custom_checks": True,
                "ai_enhanced": True,
                "payload_fuzzing": True,
                "deep_scan": True
            },
            "ai_configuration": {
                "models": {
                    "vulnerability_classifier": "gpt-4-turbo",
                    "exploit_analyzer": "claude-3-opus",
                    "payload_generator": "gemini-pro"
                },
                "api_keys": {
                    "openai": "sk-your-openai-key",
                    "anthropic": "sk-ant-your-anthropic-key",
                    "google": "your-google-ai-key"
                },
                "confidence_threshold": 0.8
            },
            "reporting": {
                "executive_summary": True,
                "technical_details": True,
                "remediation_steps": True,
                "proof_of_concept": True,
                "compliance_mapping": ["OWASP", "NIST", "PCI-DSS"]
            },
            "evasion": {
                "randomize_user_agents": True,
                "proxy_rotation": False,
                "rate_limiting": True,
                "request_delay_min": 0.5,
                "request_delay_max": 2.0
            },
            "database": {
                "type": "sqlite",
                "path": "database/elite_hunter.db",
                "backup_enabled": True,
                "encryption": True
            }
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    # Merge with defaults for missing keys
                    return self._merge_configs(default_config, config)
            except Exception as e:
                print(f"Warning: Error loading config: {e}. Using defaults.")
                return default_config
        else:
            # Create default config file
            self._save_config(default_config)
            return default_config
            
    def _merge_configs(self, default: Dict, user: Dict) -> Dict:
        """Merge user config with defaults"""
        for key, value in default.items():
            if key not in user:
                user[key] = value
            elif isinstance(value, dict) and isinstance(user[key], dict):
                user[key] = self._merge_configs(value, user[key])
        return user
        
    def _save_config(self, config: Dict):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            print(f"Warning: Could not save config: {e}")
            
    def get(self, section: str, key: str = None, default=None):
        """Get configuration value"""
        if key is None:
            return self.config.get(section, default)
        return self.config.get(section, {}).get(key, default)
        
    def set(self, section: str, key: str, value: Any):
        """Set configuration value"""
        if section not in self.config:
            self.config[section] = {}
        self.config[section][key] = value
        self._save_config(self.config)
        
    def get_user_agent(self) -> str:
        """Get randomized user agent for stealth"""
        user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:121.0) Gecko/20100101 Firefox/121.0"
        ]
        
        if self.get("evasion", "randomize_user_agents", True):
            import random
            return random.choice(user_agents)
        else:
            return self.get("general", "user_agent", user_agents[0])
            
    def get_request_delay(self) -> float:
        """Get randomized request delay for rate limiting"""
        if self.get("evasion", "rate_limiting", True):
            import random
            min_delay = self.get("evasion", "request_delay_min", 0.5)
            max_delay = self.get("evasion", "request_delay_max", 2.0)
            return random.uniform(min_delay, max_delay)
        return 0.0
        
    def is_ai_enabled(self) -> bool:
        """Check if AI features are enabled"""
        return self.get("vulnerability_scanning", "ai_enhanced", True)
        
    def get_ai_api_key(self, provider: str) -> str:
        """Get AI API key for provider"""
        return self.get("ai_configuration", "api_keys", {}).get(provider, "")
        
    def get_output_formats(self) -> list:
        """Get enabled output formats"""
        return self.get("general", "output_format", ["json", "html"])
        
    def is_stealth_mode(self) -> bool:
        """Check if stealth mode is enabled"""
        return self.get("general", "stealth_mode", True)
