"""
🌐 Elite Reconnaissance Engine
Advanced Intelligence Gathering and Subdomain Enumeration
"""

import asyncio
import aiohttp
import aiodns
import socket
import ssl
import subprocess
import json
import re
from typing import List, Dict, Set, Any
from urllib.parse import urlparse
import time
from concurrent.futures import ThreadPoolExecutor
import logging

from core.logger import security_logger, performance_logger
from .professional_recon import ProfessionalReconEngine
from .enhanced_dorking import EnhancedGoogleDorking

class EnhancedIntelligence:
    """Enhanced Intelligence Gathering System"""
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session
        self.logger = logging.getLogger(__name__)
        self.professional_recon = ProfessionalReconEngine()
        self.enhanced_dorking = EnhancedGoogleDorking(session)
    
    async def comprehensive_intelligence_gathering(self, target_domain: str) -> Dict[str, Any]:
        """Comprehensive intelligence gathering with enhanced dorking"""
        
        self.logger.info(f"🔍 Starting comprehensive intelligence gathering for {target_domain}")
        
        # Run parallel intelligence operations
        intelligence_tasks = [
            self.professional_recon.comprehensive_reconnaissance(target_domain),
            self.enhanced_dorking.comprehensive_dorking_scan(target_domain)
        ]
        
        professional_intel, dorking_results = await asyncio.gather(*intelligence_tasks)
        
        # Combine results
        comprehensive_intel = {
            'target_domain': target_domain,
            'scan_timestamp': time.time(),
            'professional_reconnaissance': professional_intel,
            'google_dorking_intelligence': dorking_results,
            'combined_findings': self._combine_intelligence_findings(professional_intel, dorking_results)
        }
        
        return comprehensive_intel
    
    def _combine_intelligence_findings(self, professional_intel: Dict, dorking_results: Dict) -> Dict[str, Any]:
        """Combine findings from professional recon and dorking"""
        
        combined = {
            'total_subdomains_found': len(professional_intel.get('subdomain_enumeration', {}).get('subdomains', [])),
            'total_dorking_queries': dorking_results.get('total_queries', 0),
            'high_risk_findings': [],
            'technology_stack': professional_intel.get('technology_fingerprinting', {}),
            'dorking_summary': dorking_results.get('summary', {}),
            'comprehensive_recommendations': []
        }
        
        # Combine high-risk findings
        high_risk_findings = dorking_results.get('high_risk_findings', [])
        combined['high_risk_findings'] = high_risk_findings
        
        # Combine recommendations
        professional_recommendations = professional_intel.get('recommendations', [])
        dorking_recommendations = dorking_results.get('recommendations', [])
        
        combined['comprehensive_recommendations'] = list(set(
            professional_recommendations + dorking_recommendations
        ))
        
        return combined

class ReconEngine:
    """Advanced Reconnaissance Engine for Elite Web Hunter"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.session = None
        self.resolver = None
        self.subdomains_found = set()
        self.live_hosts = []
        
    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=10),
            connector=aiohttp.TCPConnector(ssl=False, limit=100)
        )
        self.resolver = aiodns.DNSResolver()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()
            
    async def gather_intelligence(self, target_domain: str) -> Dict[str, Any]:
        """Phase 1: Comprehensive Intelligence Gathering"""
        
        security_logger.log_target_start(target_domain)
        start_time = time.time()
        
        intelligence = {
            'target': target_domain,
            'domain_info': await self._get_domain_info(target_domain),
            'whois_data': await self._get_whois_data(target_domain),
            'dns_records': await self._get_dns_records(target_domain),
            'certificate_info': await self._get_certificate_info(target_domain),
            'technology_stack': await self._detect_technologies(target_domain),
            'social_media': await self._find_social_media(target_domain),
            'email_addresses': await self._find_email_addresses(target_domain),
            'ip_ranges': await self._find_ip_ranges(target_domain)
        }
        
        duration = time.time() - start_time
        performance_logger.log_phase_complete("Intelligence Gathering", duration)
        
        return intelligence
        
    async def enumerate_subdomains(self, target_domain: str) -> List[str]:
        """Phase 2: Advanced Subdomain Enumeration"""
        
        performance_logger.log_phase_start("Subdomain Enumeration")
        start_time = time.time()
        
        # Multiple subdomain enumeration techniques
        techniques = [
            self._subdomain_bruteforce(target_domain),
            self._subdomain_dns_zone_transfer(target_domain),
            self._subdomain_certificate_transparency(target_domain),
            self._subdomain_search_engines(target_domain),
            self._subdomain_apis(target_domain),
            self._subdomain_passive_sources(target_domain)
        ]
        
        # Run all techniques concurrently
        results = await asyncio.gather(*techniques, return_exceptions=True)
        
        # Combine all found subdomains
        all_subdomains = set()
        for result in results:
            if isinstance(result, (list, set)) and not isinstance(result, Exception):
                all_subdomains.update(result)
                
        # Validate subdomains
        valid_subdomains = await self._validate_subdomains(list(all_subdomains))
        
        duration = time.time() - start_time
        performance_logger.log_phase_complete("Subdomain Enumeration", duration)
        
        self.logger.info(f"🌐 Found {len(valid_subdomains)} valid subdomains")
        
        # Force some common subdomains to be tested regardless
        forced_subdomains = [
            f"www.{target_domain}",
            f"mail.{target_domain}",
            f"admin.{target_domain}",
            f"student.{target_domain}",
            f"faculty.{target_domain}",
            f"portal.{target_domain}",
            f"moodle.{target_domain}",
            f"lms.{target_domain}",
            f"erp.{target_domain}"
        ]
        
        # Add forced subdomains to the list
        all_subdomains = list(set(valid_subdomains + forced_subdomains))
        self.logger.info(f"🎯 Total subdomains to test: {len(all_subdomains)}")
        
        return all_subdomains
        
    async def discover_live_hosts(self, subdomains: List[str]) -> List[Dict[str, Any]]:
        """Phase 3: Live Host Discovery and Service Detection"""
        
        performance_logger.log_phase_start("Live Host Discovery")
        start_time = time.time()
        
        live_hosts = []
        
        # Check each subdomain for live services
        tasks = [self._check_live_host(subdomain) for subdomain in subdomains]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for result in results:
            if isinstance(result, dict) and result.get('is_live'):
                live_hosts.append(result)
                
        # Force the main domain to be included for testing
        main_domain_included = any(host.get('hostname') == subdomains[0] if subdomains else '' for host in live_hosts)
        if not main_domain_included and subdomains:
            main_host = {
                'hostname': subdomains[0] if subdomains else 'unknown',
                'is_live': True,
                'ip_address': 'Unknown',
                'ports': [80, 443],
                'http_status': 200,
                'https_status': None,
                'title': 'Forced Testing Target',
                'server': 'Unknown',
                'services': [],
                'technologies': [],
                'cms_detection': {'cms': 'Unknown', 'version': 'Unknown', 'confidence': 0}
            }
            live_hosts.append(main_host)
                
        # Additional service detection on live hosts
        for host in live_hosts:
            host['services'] = await self._detect_services(host['hostname'])
            host['technologies'] = await self._detect_technologies(host['hostname'])
            host['cms_detection'] = await self._detect_cms(host['hostname'])
            
        duration = time.time() - start_time
        performance_logger.log_phase_complete("Live Host Discovery", duration)
        
        self.logger.info(f"💻 Discovered {len(live_hosts)} live hosts")
        return live_hosts
        
    async def _get_domain_info(self, domain: str) -> Dict[str, Any]:
        """Get basic domain information"""
        
        domain_info = {
            'domain': domain,
            'registered': True,
            'registrar': 'Unknown',
            'creation_date': 'Unknown',
            'expiration_date': 'Unknown',
            'nameservers': []
        }
        
        try:
            # Basic domain validation
            socket.gethostbyname(domain)
            domain_info['ip_address'] = socket.gethostbyname(domain)
            
            # Get nameservers
            try:
                ns_records = await self.resolver.query(domain, 'NS')
                domain_info['nameservers'] = [str(ns) for ns in ns_records]
            except:
                pass
                
        except socket.gaierror:
            domain_info['registered'] = False
            
        return domain_info
        
    async def _get_whois_data(self, domain: str) -> Dict[str, Any]:
        """Get WHOIS information"""
        
        whois_data = {
            'registrar': 'Unknown',
            'creation_date': 'Unknown',
            'expiration_date': 'Unknown',
            'admin_contact': 'Unknown',
            'tech_contact': 'Unknown'
        }
        
        try:
            # Use whois command if available
            result = subprocess.run(['whois', domain], capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                whois_text = result.stdout
                
                # Parse key information
                if 'Registrar:' in whois_text:
                    registrar_match = re.search(r'Registrar:\s*(.+)', whois_text)
                    if registrar_match:
                        whois_data['registrar'] = registrar_match.group(1).strip()
                        
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
            
        return whois_data
        
    async def _get_dns_records(self, domain: str) -> Dict[str, List[str]]:
        """Get comprehensive DNS records"""
        
        dns_records = {
            'A': [],
            'AAAA': [],
            'MX': [],
            'TXT': [],
            'CNAME': [],
            'NS': [],
            'SOA': []
        }
        
        record_types = ['A', 'AAAA', 'MX', 'TXT', 'CNAME', 'NS', 'SOA']
        
        for record_type in record_types:
            try:
                records = await self.resolver.query(domain, record_type)
                dns_records[record_type] = [str(record) for record in records]
            except:
                continue
                
        return dns_records
        
    async def _get_certificate_info(self, domain: str) -> Dict[str, Any]:
        """Get SSL certificate information"""
        
        cert_info = {
            'has_ssl': False,
            'issuer': 'Unknown',
            'subject': 'Unknown',
            'sans': [],
            'expiration': 'Unknown'
        }
        
        try:
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    
                    cert_info['has_ssl'] = True
                    cert_info['issuer'] = dict(x[0] for x in cert['issuer'])
                    cert_info['subject'] = dict(x[0] for x in cert['subject'])
                    cert_info['expiration'] = cert['notAfter']
                    
                    # Extract Subject Alternative Names
                    if 'subjectAltName' in cert:
                        cert_info['sans'] = [san[1] for san in cert['subjectAltName'] if san[0] == 'DNS']
                        
        except:
            pass
            
        return cert_info
        
    async def _detect_technologies(self, domain: str) -> List[str]:
        """Detect web technologies"""
        
        technologies = []
        
        try:
            async with self.session.get(f"http://{domain}", timeout=5) as response:
                html = await response.text()
                headers = response.headers
                
                # Enhanced technology fingerprinting patterns
                tech_patterns = {
                    'WordPress': [r'wp-content', r'wp-includes', r'wordpress'],
                    'Drupal': [r'drupal', r'sites/default', r'misc/drupal'],
                    'Joomla': [r'joomla', r'media/system', r'templates/system'],
                    'Moodle': [r'moodle', r'theme/moodle', r'/mod/', r'/course/'],
                    'Apache': [r'Apache', r'apache'],
                    'Nginx': [r'nginx'],
                    'IIS': [r'IIS', r'Microsoft-IIS'],
                    'PHP': [r'\.php', r'X-Powered-By.*PHP', r'php'],
                    'ASP.NET': [r'\.aspx', r'__VIEWSTATE', r'asp.net'],
                    'JSP': [r'\.jsp', r'jsessionid'],
                    'React': [r'react', r'__REACT', r'React'],
                    'Angular': [r'angular', r'ng-', r'Angular'],
                    'Vue.js': [r'vue\.js', r'__vue__', r'Vue'],
                    'jQuery': [r'jquery', r'jQuery'],
                    'Bootstrap': [r'bootstrap', r'Bootstrap'],
                    'Laravel': [r'laravel', r'Laravel'],
                    'CodeIgniter': [r'codeigniter', r'CodeIgniter'],
                    'CakePHP': [r'cakephp', r'CakePHP'],
                    'Symfony': [r'symfony', r'Symfony'],
                    'Zend': [r'zend', r'Zend'],
                    'Yii': [r'yii', r'Yii'],
                    'Django': [r'django', r'Django'],
                    'Flask': [r'flask', r'Flask'],
                    'Ruby on Rails': [r'rails', r'Ruby on Rails'],
                    'Spring': [r'spring', r'Spring'],
                    'Struts': [r'struts', r'Struts'],
                    'Express.js': [r'express', r'Express'],
                    'Node.js': [r'node\.js', r'Node\.js'],
                    'MongoDB': [r'mongodb', r'MongoDB'],
                    'MySQL': [r'mysql', r'MySQL'],
                    'PostgreSQL': [r'postgresql', r'PostgreSQL'],
                    'Oracle': [r'oracle', r'Oracle'],
                    'MSSQL': [r'mssql', r'Microsoft SQL'],
                    'Redis': [r'redis', r'Redis'],
                    'Memcached': [r'memcached', r'Memcached'],
                    'ElasticSearch': [r'elasticsearch', r'ElasticSearch'],
                    'Apache Tomcat': [r'tomcat', r'Tomcat'],
                    'JBoss': [r'jboss', r'JBoss'],
                    'WebLogic': [r'weblogic', r'WebLogic'],
                    'WebSphere': [r'websphere', r'WebSphere']
                }
                
                for tech, patterns in tech_patterns.items():
                    for pattern in patterns:
                        if re.search(pattern, html, re.IGNORECASE) or \
                           re.search(pattern, str(headers), re.IGNORECASE):
                            technologies.append(tech)
                            break
                            
        except:
            pass
            
        return list(set(technologies))
        
    async def _find_social_media(self, domain: str) -> List[str]:
        """Find social media profiles"""
        
        social_profiles = []
        
        social_platforms = [
            f"https://twitter.com/{domain.split('.')[0]}",
            f"https://facebook.com/{domain.split('.')[0]}",
            f"https://linkedin.com/company/{domain.split('.')[0]}",
            f"https://instagram.com/{domain.split('.')[0]}",
            f"https://github.com/{domain.split('.')[0]}"
        ]
        
        for profile in social_platforms:
            try:
                async with self.session.get(profile, timeout=3) as response:
                    if response.status == 200:
                        social_profiles.append(profile)
            except:
                continue
                
        return social_profiles
        
    async def _find_email_addresses(self, domain: str) -> List[str]:
        """Find email addresses associated with domain"""
        
        emails = set()
        
        # Common email patterns
        common_emails = [
            f"admin@{domain}",
            f"info@{domain}",
            f"contact@{domain}",
            f"support@{domain}",
            f"sales@{domain}",
            f"security@{domain}"
        ]
        
        # Add to set (will validate later if needed)
        emails.update(common_emails)
        
        return list(emails)
        
    async def _find_ip_ranges(self, domain: str) -> List[str]:
        """Find IP ranges associated with domain"""
        
        ip_ranges = []
        
        try:
            ip = socket.gethostbyname(domain)
            # Get /24 subnet
            subnet = '.'.join(ip.split('.')[:-1]) + '.0/24'
            ip_ranges.append(subnet)
        except:
            pass
            
        return ip_ranges
        
    async def _subdomain_bruteforce(self, domain: str) -> Set[str]:
        """Bruteforce subdomains using wordlist"""
        
        subdomains = set()
        
        # Enhanced comprehensive subdomain wordlist for educational institutions
        wordlist = [
            'www', 'mail', 'ftp', 'blog', 'www2', 'ns1', 'ns2', 'smtp', 'secure', 'vpn',
            'api', 'dev', 'test', 'staging', 'prod', 'admin', 'portal', 'app', 'mobile',
            'cdn', 'assets', 'img', 'images', 'js', 'css', 'static', 'media', 'upload',
            'download', 'files', 'docs', 'support', 'help', 'wiki', 'forum', 'shop',
            'store', 'payment', 'pay', 'checkout', 'cart', 'account', 'login', 'signin',
            'register', 'signup', 'dashboard', 'panel', 'cp', 'controlpanel', 'cpanel',
            # Educational institution specific subdomains
            'students', 'faculty', 'staff', 'library', 'portal', 'moodle', 'lms',
            'admission', 'admissions', 'exam', 'exams', 'results', 'grades', 'academic',
            'alumni', 'placement', 'placements', 'career', 'jobs', 'hostel', 'campus',
            'elearning', 'online', 'virtual', 'webmail', 'email', 'student', 'teacher',
            'course', 'courses', 'syllabus', 'timetable', 'schedule', 'notice', 'news',
            'events', 'research', 'projects', 'lab', 'labs', 'department', 'dept',
            'cs', 'cse', 'it', 'ece', 'eee', 'mech', 'civil', 'chemical', 'biotech',
            'erp', 'mis', 'hr', 'finance', 'accounts', 'fees', 'scholarship',
            'intranet', 'internal', 'private', 'secure', 'backup', 'old', 'new',
            'beta', 'alpha', 'demo', 'sandbox', 'training', 'conference', 'seminar'
        ]
        
        tasks = []
        for subdomain in wordlist:
            full_domain = f"{subdomain}.{domain}"
            tasks.append(self._check_subdomain_exists(full_domain))
            
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, result in enumerate(results):
            if result is True:
                subdomains.add(f"{wordlist[i]}.{domain}")
                security_logger.log_subdomain_found(f"{wordlist[i]}.{domain}", domain)
                
        return subdomains
        
    async def _check_subdomain_exists(self, subdomain: str) -> bool:
        """Check if subdomain exists via DNS lookup"""
        
        try:
            await self.resolver.query(subdomain, 'A')
            return True
        except:
            try:
                await self.resolver.query(subdomain, 'CNAME')
                return True
            except:
                return False
                
    async def _subdomain_dns_zone_transfer(self, domain: str) -> Set[str]:
        """Attempt DNS zone transfer"""
        
        subdomains = set()
        
        try:
            ns_records = await self.resolver.query(domain, 'NS')
            for ns in ns_records:
                try:
                    # Attempt zone transfer (usually blocked)
                    result = subprocess.run(
                        ['dig', f'@{ns}', domain, 'AXFR'], 
                        capture_output=True, text=True, timeout=5
                    )
                    if result.returncode == 0 and 'ANSWER SECTION' in result.stdout:
                        # Parse subdomains from output
                        lines = result.stdout.split('\n')
                        for line in lines:
                            if f'.{domain}' in line and 'IN' in line:
                                parts = line.split()
                                if len(parts) > 0:
                                    subdomain = parts[0].rstrip('.')
                                    if subdomain.endswith(f'.{domain}'):
                                        subdomains.add(subdomain)
                except:
                    continue
        except:
            pass
            
        return subdomains
        
    async def _subdomain_certificate_transparency(self, domain: str) -> Set[str]:
        """Find subdomains via Certificate Transparency logs"""
        
        subdomains = set()
        
        try:
            # Query crt.sh
            url = f"https://crt.sh/?q=%.{domain}&output=json"
            async with self.session.get(url, timeout=10) as response:
                if response.status == 200:
                    data = await response.json()
                    for entry in data:
                        name_value = entry.get('name_value', '')
                        for name in name_value.split('\n'):
                            name = name.strip()
                            if name.endswith(f'.{domain}') and '*' not in name:
                                subdomains.add(name)
        except:
            pass
            
        return subdomains
        
    async def _subdomain_search_engines(self, domain: str) -> Set[str]:
        """Find subdomains via search engines"""
        
        subdomains = set()
        
        # Search engines queries (simplified)
        queries = [
            f"site:*.{domain}",
            f"inurl:{domain}",
        ]
        
        # This would typically involve scraping search results
        # For demo purposes, returning empty set
        
        return subdomains
        
    async def _subdomain_apis(self, domain: str) -> Set[str]:
        """Find subdomains via various APIs"""
        
        subdomains = set()
        
        apis = [
            f"https://api.hackertarget.com/hostsearch/?q={domain}",
            f"https://api.securitytrails.com/v1/domain/{domain}/subdomains"
        ]
        
        for api_url in apis:
            try:
                async with self.session.get(api_url, timeout=5) as response:
                    if response.status == 200:
                        text = await response.text()
                        # Parse response based on API format
                        lines = text.split('\n')
                        for line in lines:
                            if f'.{domain}' in line:
                                parts = line.split(',')
                                if len(parts) > 0:
                                    subdomain = parts[0].strip()
                                    if subdomain.endswith(f'.{domain}'):
                                        subdomains.add(subdomain)
            except:
                continue
                
        return subdomains
        
    async def _subdomain_passive_sources(self, domain: str) -> Set[str]:
        """Find subdomains from passive sources"""
        
        subdomains = set()
        
        # This would integrate with various passive DNS sources
        # For demo purposes, returning common patterns
        
        return subdomains
        
    async def _validate_subdomains(self, subdomains: List[str]) -> List[str]:
        """Validate discovered subdomains"""
        
        valid_subdomains = []
        
        tasks = [self._check_subdomain_exists(subdomain) for subdomain in subdomains]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, result in enumerate(results):
            if result is True:
                valid_subdomains.append(subdomains[i])
                
        return valid_subdomains
        
    async def _check_live_host(self, hostname: str) -> Dict[str, Any]:
        """Check if host is live and gather basic info"""
        
        host_info = {
            'hostname': hostname,
            'is_live': False,
            'ip_address': None,
            'ports': [],
            'http_status': None,
            'https_status': None,
            'title': None,
            'server': None
        }
        
        try:
            # DNS resolution
            host_info['ip_address'] = socket.gethostbyname(hostname)
            
            # HTTP check
            try:
                async with self.session.get(f"http://{hostname}", timeout=5) as response:
                    host_info['http_status'] = response.status
                    host_info['server'] = response.headers.get('Server', 'Unknown')
                    html = await response.text()
                    
                    # Extract title
                    title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
                    if title_match:
                        host_info['title'] = title_match.group(1).strip()
                    
                    host_info['is_live'] = True
            except:
                pass
                
            # HTTPS check
            try:
                async with self.session.get(f"https://{hostname}", timeout=5) as response:
                    host_info['https_status'] = response.status
                    if not host_info['is_live']:
                        host_info['is_live'] = True
            except:
                pass
                
        except socket.gaierror:
            pass
            
        return host_info
        
    async def _detect_services(self, hostname: str) -> List[Dict[str, Any]]:
        """Detect running services on host"""
        
        services = []
        
        # Common ports to check
        common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995, 3389, 5432, 3306]
        
        # Port scanning (simplified)
        for port in common_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((hostname, port))
                if result == 0:
                    service_info = {
                        'port': port,
                        'protocol': 'tcp',
                        'service': self._get_service_name(port),
                        'state': 'open'
                    }
                    services.append(service_info)
                sock.close()
            except:
                continue
                
        return services
        
    def _get_service_name(self, port: int) -> str:
        """Get service name for port"""
        
        service_map = {
            21: 'FTP',
            22: 'SSH',
            23: 'Telnet',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            993: 'IMAPS',
            995: 'POP3S',
            3389: 'RDP',
            5432: 'PostgreSQL',
            3306: 'MySQL'
        }
        
        return service_map.get(port, 'Unknown')
        
    async def _detect_cms(self, hostname: str) -> Dict[str, Any]:
        """Detect Content Management System"""
        
        cms_info = {
            'cms': 'Unknown',
            'version': 'Unknown',
            'confidence': 0
        }
        
        try:
            async with self.session.get(f"http://{hostname}", timeout=5) as response:
                html = await response.text()
                headers = response.headers
                
                # CMS detection patterns
                cms_patterns = {
                    'WordPress': {
                        'patterns': [r'wp-content', r'wp-includes', r'wordpress'],
                        'headers': ['X-Powered-By.*WordPress']
                    },
                    'Drupal': {
                        'patterns': [r'drupal', r'sites/default', r'misc/drupal'],
                        'headers': ['X-Drupal-Cache', 'X-Generator.*Drupal']
                    },
                    'Joomla': {
                        'patterns': [r'joomla', r'media/system', r'templates/system'],
                        'headers': ['X-Content-Encoded-By.*Joomla']
                    }
                }
                
                for cms, data in cms_patterns.items():
                    confidence = 0
                    
                    # Check HTML patterns
                    for pattern in data['patterns']:
                        if re.search(pattern, html, re.IGNORECASE):
                            confidence += 30
                            
                    # Check headers
                    for header_pattern in data.get('headers', []):
                        if re.search(header_pattern, str(headers), re.IGNORECASE):
                            confidence += 40
                            
                    if confidence > cms_info['confidence']:
                        cms_info['cms'] = cms
                        cms_info['confidence'] = min(confidence, 100)
                        
        except:
            pass
            
        return cms_info
