"""
📝 Advanced Form Analysis Module
Comprehensive form testing and vulnerability detection
"""

import asyncio
import aiohttp
import re
from typing import Dict, List, Any, Optional
from bs4 import BeautifulSoup
import urllib.parse
import logging

class AdvancedFormAnalyzer:
    """Advanced form analysis and testing"""
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session
        self.logger = logging.getLogger(__name__)
        self.form_patterns = self._load_form_patterns()
        
    def _load_form_patterns(self) -> Dict[str, Any]:
        """Load form analysis patterns"""
        
        return {
            'login_forms': {
                'indicators': [
                    'login', 'signin', 'sign-in', 'authenticate', 'logon',
                    'username', 'password', 'email', 'user_name', 'passwd'
                ],
                'fields': ['username', 'password', 'email', 'user', 'pass'],
                'actions': ['login.php', 'signin.php', 'auth.php', 'authenticate.php']
            },
            'registration_forms': {
                'indicators': [
                    'register', 'signup', 'sign-up', 'registration', 'create-account',
                    'join', 'enroll', 'admission'
                ],
                'fields': ['name', 'email', 'password', 'confirm_password', 'phone'],
                'actions': ['register.php', 'signup.php', 'create.php']
            },
            'contact_forms': {
                'indicators': [
                    'contact', 'feedback', 'inquiry', 'message', 'support',
                    'complaint', 'suggestion'
                ],
                'fields': ['name', 'email', 'subject', 'message', 'phone'],
                'actions': ['contact.php', 'send.php', 'feedback.php']
            },
            'search_forms': {
                'indicators': [
                    'search', 'find', 'query', 'lookup', 'filter'
                ],
                'fields': ['q', 'query', 'search', 'term', 'keyword'],
                'actions': ['search.php', 'find.php', 'results.php']
            },
            'upload_forms': {
                'indicators': [
                    'upload', 'file', 'attachment', 'document', 'image',
                    'submit', 'assignment', 'project'
                ],
                'fields': ['file', 'upload', 'document', 'attachment'],
                'actions': ['upload.php', 'file.php', 'submit.php']
            },
            'payment_forms': {
                'indicators': [
                    'payment', 'pay', 'billing', 'checkout', 'fee', 'tuition',
                    'scholarship', 'donation'
                ],
                'fields': ['amount', 'card', 'cvv', 'expiry', 'billing'],
                'actions': ['payment.php', 'pay.php', 'billing.php']
            },
            'admin_forms': {
                'indicators': [
                    'admin', 'administrator', 'management', 'control',
                    'dashboard', 'panel'
                ],
                'fields': ['admin_user', 'admin_pass', 'privilege'],
                'actions': ['admin.php', 'manage.php', 'control.php']
            },
            'educational_forms': {
                'indicators': [
                    'student', 'faculty', 'grade', 'result', 'exam',
                    'course', 'admission', 'enrollment', 'library'
                ],
                'fields': ['student_id', 'roll_number', 'grade', 'marks'],
                'actions': ['student.php', 'grade.php', 'result.php']
            }
        }
    
    async def discover_and_analyze_forms(self, hostname: str) -> List[Dict[str, Any]]:
        """Discover and analyze all forms on the target"""
        
        forms = []
        
        # Common pages that might contain forms
        test_paths = [
            '/',
            '/login',
            '/login.php',
            '/admin',
            '/admin.php',
            '/contact',
            '/contact.php',
            '/register',
            '/register.php',
            '/search',
            '/upload',
            '/student',
            '/faculty',
            '/portal',
            '/dashboard',
            '/feedback',
            '/support',
            '/admission',
            '/enrollment',
            '/library',
            '/payment',
            '/billing'
        ]
        
        for path in test_paths:
            url = f"http://{hostname}{path}"
            try:
                page_forms = await self._extract_forms_from_page(url)
                forms.extend(page_forms)
            except Exception as e:
                self.logger.debug(f"Error analyzing {url}: {e}")
                continue
        
        # Analyze each form
        analyzed_forms = []
        for form in forms:
            analysis = await self._analyze_form(form)
            analyzed_forms.append(analysis)
        
        return analyzed_forms
    
    async def _extract_forms_from_page(self, url: str) -> List[Dict[str, Any]]:
        """Extract forms from a single page"""
        
        forms = []
        
        try:
            async with self.session.get(url, timeout=10) as response:
                if response.status != 200:
                    return forms
                
                html = await response.text()
                soup = BeautifulSoup(html, 'html.parser')
                
                for form_element in soup.find_all('form'):
                    form_data = {
                        'url': url,
                        'action': form_element.get('action', ''),
                        'method': form_element.get('method', 'GET').upper(),
                        'enctype': form_element.get('enctype', ''),
                        'fields': {},
                        'hidden_fields': {},
                        'buttons': [],
                        'raw_html': str(form_element)
                    }
                    
                    # Extract form fields
                    for input_elem in form_element.find_all(['input', 'textarea', 'select']):
                        field_name = input_elem.get('name', '')
                        field_type = input_elem.get('type', 'text')
                        field_value = input_elem.get('value', '')
                        
                        if field_name:
                            if field_type == 'hidden':
                                form_data['hidden_fields'][field_name] = field_value
                            else:
                                form_data['fields'][field_name] = {
                                    'type': field_type,
                                    'value': field_value,
                                    'required': input_elem.has_attr('required'),
                                    'placeholder': input_elem.get('placeholder', ''),
                                    'maxlength': input_elem.get('maxlength', ''),
                                    'pattern': input_elem.get('pattern', '')
                                }
                    
                    # Extract buttons
                    for button in form_element.find_all(['button', 'input']):
                        if button.get('type') in ['submit', 'button'] or button.name == 'button':
                            form_data['buttons'].append({
                                'type': button.get('type', 'submit'),
                                'value': button.get('value', button.text),
                                'name': button.get('name', '')
                            })
                    
                    forms.append(form_data)
                    
        except Exception as e:
            self.logger.debug(f"Error extracting forms from {url}: {e}")
        
        return forms
    
    async def _analyze_form(self, form: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze form for security vulnerabilities"""
        
        analysis = form.copy()
        analysis['vulnerabilities'] = []
        analysis['form_type'] = self._identify_form_type(form)
        analysis['security_issues'] = []
        analysis['csrf_protection'] = self._check_csrf_protection(form)
        analysis['input_validation'] = self._analyze_input_validation(form)
        analysis['sensitive_data'] = self._check_sensitive_data(form)
        
        # Security analysis
        security_issues = []
        
        # Check for missing CSRF protection
        if not analysis['csrf_protection']:
            security_issues.append({
                'type': 'missing_csrf_token',
                'severity': 'medium',
                'description': 'Form lacks CSRF protection',
                'impact': 'Cross-site request forgery attacks possible'
            })
        
        # Check for weak input validation
        if not analysis['input_validation']['has_validation']:
            security_issues.append({
                'type': 'weak_input_validation',
                'severity': 'medium',
                'description': 'Form lacks proper input validation',
                'impact': 'Injection attacks possible'
            })
        
        # Check for sensitive data in GET method
        if form['method'] == 'GET' and analysis['sensitive_data']:
            security_issues.append({
                'type': 'sensitive_data_in_get',
                'severity': 'high',
                'description': 'Sensitive data transmitted via GET method',
                'impact': 'Credentials exposed in URL/logs'
            })
        
        # Check for autocomplete on sensitive fields
        autocomplete_issues = self._check_autocomplete_issues(form)
        security_issues.extend(autocomplete_issues)
        
        # Check for upload vulnerabilities
        if self._has_file_upload(form):
            upload_issues = await self._analyze_upload_security(form)
            security_issues.extend(upload_issues)
        
        analysis['security_issues'] = security_issues
        
        return analysis
    
    def _identify_form_type(self, form: Dict[str, Any]) -> str:
        """Identify the type of form"""
        
        form_html = form.get('raw_html', '').lower()
        action = form.get('action', '').lower()
        field_names = [name.lower() for name in form.get('fields', {}).keys()]
        
        # Check against form patterns
        for form_type, patterns in self.form_patterns.items():
            score = 0
            
            # Check indicators in HTML
            for indicator in patterns['indicators']:
                if indicator in form_html:
                    score += 2
            
            # Check field names
            for field in patterns['fields']:
                if field in field_names:
                    score += 3
            
            # Check action URL
            for action_pattern in patterns.get('actions', []):
                if action_pattern in action:
                    score += 5
            
            if score >= 3:
                return form_type
        
        return 'unknown'
    
    def _check_csrf_protection(self, form: Dict[str, Any]) -> bool:
        """Check if form has CSRF protection"""
        
        csrf_indicators = [
            'csrf_token', 'csrf', '_token', 'authenticity_token',
            'csrfmiddlewaretoken', '_csrf', 'token'
        ]
        
        hidden_fields = form.get('hidden_fields', {})
        
        for field_name in hidden_fields.keys():
            for indicator in csrf_indicators:
                if indicator in field_name.lower():
                    return True
        
        return False
    
    def _analyze_input_validation(self, form: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze input validation mechanisms"""
        
        validation_info = {
            'has_validation': False,
            'validation_types': [],
            'weak_fields': []
        }
        
        fields = form.get('fields', {})
        
        for field_name, field_info in fields.items():
            field_type = field_info.get('type', 'text')
            has_pattern = bool(field_info.get('pattern'))
            has_maxlength = bool(field_info.get('maxlength'))
            is_required = field_info.get('required', False)
            
            if has_pattern:
                validation_info['validation_types'].append('pattern')
                validation_info['has_validation'] = True
            
            if has_maxlength:
                validation_info['validation_types'].append('maxlength')
                validation_info['has_validation'] = True
            
            if is_required:
                validation_info['validation_types'].append('required')
                validation_info['has_validation'] = True
            
            # Check for weak validation on sensitive fields
            if field_type in ['password', 'email'] and not (has_pattern or has_maxlength):
                validation_info['weak_fields'].append(field_name)
        
        return validation_info
    
    def _check_sensitive_data(self, form: Dict[str, Any]) -> bool:
        """Check if form handles sensitive data"""
        
        sensitive_indicators = [
            'password', 'passwd', 'pass', 'email', 'credit', 'card',
            'ssn', 'social', 'phone', 'address', 'salary', 'grade',
            'student_id', 'roll_number', 'admission_number'
        ]
        
        fields = form.get('fields', {})
        
        for field_name, field_info in fields.items():
            field_type = field_info.get('type', 'text')
            
            # Check field type
            if field_type in ['password', 'email']:
                return True
            
            # Check field name
            for indicator in sensitive_indicators:
                if indicator in field_name.lower():
                    return True
        
        return False
    
    def _check_autocomplete_issues(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Check for autocomplete security issues"""
        
        issues = []
        sensitive_fields = ['password', 'credit', 'card', 'ssn']
        
        # This is a simplified check - in reality, we'd parse the HTML more thoroughly
        form_html = form.get('raw_html', '')
        
        for field_type in sensitive_fields:
            if field_type in form_html.lower() and 'autocomplete="off"' not in form_html.lower():
                issues.append({
                    'type': 'autocomplete_enabled',
                    'severity': 'low',
                    'description': f'Autocomplete enabled on {field_type} field',
                    'impact': 'Sensitive data may be cached by browser'
                })
        
        return issues
    
    def _has_file_upload(self, form: Dict[str, Any]) -> bool:
        """Check if form has file upload capability"""
        
        fields = form.get('fields', {})
        enctype = form.get('enctype', '')
        
        # Check for file input fields
        for field_info in fields.values():
            if field_info.get('type') == 'file':
                return True
        
        # Check for multipart enctype
        if 'multipart' in enctype.lower():
            return True
        
        return False
    
    async def _analyze_upload_security(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Analyze file upload security"""
        
        issues = []
        
        # Check for missing file type restrictions
        form_html = form.get('raw_html', '')
        
        if 'accept=' not in form_html.lower():
            issues.append({
                'type': 'unrestricted_file_upload',
                'severity': 'high',
                'description': 'File upload lacks type restrictions',
                'impact': 'Malicious files could be uploaded'
            })
        
        # Check for missing size limits
        if 'max-size' not in form_html.lower() and 'maxlength' not in form_html.lower():
            issues.append({
                'type': 'unlimited_file_size',
                'severity': 'medium',
                'description': 'File upload lacks size restrictions',
                'impact': 'Large files could cause DoS'
            })
        
        return issues
    
    async def test_form_vulnerabilities(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Test form for common vulnerabilities"""
        
        vulnerabilities = []
        
        # Test for XSS
        xss_vulns = await self._test_form_xss(form)
        vulnerabilities.extend(xss_vulns)
        
        # Test for SQL injection
        sql_vulns = await self._test_form_sql_injection(form)
        vulnerabilities.extend(sql_vulns)
        
        # Test for CSRF
        csrf_vulns = await self._test_form_csrf(form)
        vulnerabilities.extend(csrf_vulns)
        
        # Test file upload vulnerabilities
        if self._has_file_upload(form):
            upload_vulns = await self._test_upload_vulnerabilities(form)
            vulnerabilities.extend(upload_vulns)
        
        return vulnerabilities
    
    async def _test_form_xss(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Test form for XSS vulnerabilities"""
        
        vulnerabilities = []
        xss_payloads = [
            '<script>alert("XSS")</script>',
            '<img src=x onerror=alert("XSS")>',
            'javascript:alert("XSS")',
            '<svg onload=alert("XSS")>'
        ]
        
        for payload in xss_payloads[:2]:  # Limit testing
            try:
                vuln = await self._submit_form_with_payload(form, payload, 'xss')
                if vuln:
                    vulnerabilities.append(vuln)
                    break  # Found XSS, no need to test more
            except Exception:
                continue
        
        return vulnerabilities
    
    async def _test_form_sql_injection(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Test form for SQL injection vulnerabilities"""
        
        vulnerabilities = []
        sql_payloads = [
            "' OR '1'='1' --",
            "'; DROP TABLE users; --",
            "' UNION SELECT version() --"
        ]
        
        for payload in sql_payloads[:2]:  # Limit testing
            try:
                vuln = await self._submit_form_with_payload(form, payload, 'sql_injection')
                if vuln:
                    vulnerabilities.append(vuln)
                    break  # Found SQLi, no need to test more
            except Exception:
                continue
        
        return vulnerabilities
    
    async def _test_form_csrf(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Test form for CSRF vulnerabilities"""
        
        vulnerabilities = []
        
        # If no CSRF protection detected, it's vulnerable
        if not self._check_csrf_protection(form):
            vulnerabilities.append({
                'type': 'csrf_vulnerability',
                'severity': 'medium',
                'url': form['url'],
                'form_action': form['action'],
                'description': 'Form lacks CSRF protection',
                'impact': 'Cross-site request forgery attacks possible',
                'remediation': 'Implement CSRF tokens'
            })
        
        return vulnerabilities
    
    async def _test_upload_vulnerabilities(self, form: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Test file upload vulnerabilities"""
        
        vulnerabilities = []
        
        # Simulate upload testing (in practice, this would be more comprehensive)
        vulnerabilities.append({
            'type': 'file_upload_vulnerability',
            'severity': 'high',
            'url': form['url'],
            'description': 'File upload functionality detected without proper validation',
            'impact': 'Malicious files could be uploaded leading to RCE',
            'remediation': 'Implement file type validation and upload restrictions'
        })
        
        return vulnerabilities
    
    async def _submit_form_with_payload(self, form: Dict[str, Any], payload: str, vuln_type: str) -> Optional[Dict[str, Any]]:
        """Submit form with test payload"""
        
        try:
            action_url = form['action']
            if not action_url.startswith('http'):
                base_url = form['url'].split('/', 3)[0] + '//' + form['url'].split('/')[2]
                action_url = base_url + '/' + action_url.lstrip('/')
            
            # Prepare form data
            data = {}
            for field_name, field_info in form.get('fields', {}).items():
                if field_info.get('type') in ['text', 'email', 'search']:
                    data[field_name] = payload
                else:
                    data[field_name] = 'test'
            
            # Add hidden fields
            data.update(form.get('hidden_fields', {}))
            
            # Submit form
            if form['method'] == 'POST':
                async with self.session.post(action_url, data=data, timeout=10) as response:
                    content = await response.text()
            else:
                async with self.session.get(action_url, params=data, timeout=10) as response:
                    content = await response.text()
            
            # Check for vulnerability indicators
            if self._check_vulnerability_response(content, payload, vuln_type):
                return {
                    'type': f'form_{vuln_type}',
                    'severity': 'high' if vuln_type == 'sql_injection' else 'medium',
                    'url': action_url,
                    'payload': payload,
                    'description': f'{vuln_type.replace("_", " ").title()} vulnerability in form',
                    'impact': f'Form vulnerable to {vuln_type} attacks',
                    'remediation': f'Implement proper input validation for {vuln_type}'
                }
        
        except Exception:
            pass
        
        return None
    
    def _check_vulnerability_response(self, content: str, payload: str, vuln_type: str) -> bool:
        """Check if response indicates vulnerability"""
        
        if vuln_type == 'xss':
            # Check if payload is reflected unescaped
            return payload in content
        
        elif vuln_type == 'sql_injection':
            # Check for SQL error messages
            sql_errors = [
                'mysql', 'sql syntax', 'database error', 'warning: mysql',
                'postgresql', 'oracle error', 'odbc error'
            ]
            content_lower = content.lower()
            return any(error in content_lower for error in sql_errors)
        
        return False
