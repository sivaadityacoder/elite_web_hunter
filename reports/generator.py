"""
📊 Elite Report Generator
Professional Security Assessment Reports
"""

import json
import os
import time
from datetime import datetime
from typing import Dict, List, Any
import base64
from jinja2 import Template
import logging

class ReportGenerator:
    """Elite Professional Report Generator"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    async def generate_report(self, target_domain: str, intelligence: Dict, 
                            subdomains: List[str], live_hosts: List[Dict],
                            vulnerabilities: List[Dict], exploits: Dict, 
                            output_dir: str) -> Dict[str, Any]:
        """Generate comprehensive security report"""
        
        self.logger.info("📊 Generating Elite Security Report...")
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_name = f"elite_security_report_{target_domain.replace('.', '_')}_{timestamp}_sivaaditya"
        
        # Generate report data
        report_data = self._compile_report_data(
            target_domain, intelligence, subdomains, 
            live_hosts, vulnerabilities, exploits
        )
        
        # Generate different report formats
        reports = {}
        
        # JSON Report
        json_path = os.path.join(output_dir, f"{report_name}.json")
        await self._generate_json_report(report_data, json_path)
        reports['json'] = json_path
        
        # HTML Report
        html_path = os.path.join(output_dir, f"{report_name}.html")
        await self._generate_html_report(report_data, html_path)
        reports['html'] = html_path
        
        # Executive Summary
        exec_path = os.path.join(output_dir, f"{report_name}_executive.html")
        await self._generate_executive_summary(report_data, exec_path)
        reports['executive'] = exec_path
        
        # Technical Report
        tech_path = os.path.join(output_dir, f"{report_name}_technical.html")
        await self._generate_technical_report(report_data, tech_path)
        reports['technical'] = tech_path
        
        self.logger.info(f"✅ Reports generated successfully in {output_dir}")
        
        return {
            'path': html_path,
            'reports': reports,
            'vuln_count': len(vulnerabilities),
            'critical_count': len([v for v in vulnerabilities if v.get('severity') == 'critical']),
            'target': target_domain,
            'timestamp': timestamp
        }
        
    def _compile_report_data(self, target_domain: str, intelligence: Dict,
                           subdomains: List[str], live_hosts: List[Dict],
                           vulnerabilities: List[Dict], exploits: Dict) -> Dict[str, Any]:
        """Compile all scan data into report structure"""
        
        # Calculate statistics
        stats = self._calculate_statistics(vulnerabilities, subdomains, live_hosts)
        
        # Risk assessment
        risk_assessment = self._assess_risk(vulnerabilities, exploits)
        
        # Categorize vulnerabilities
        vuln_categories = self._categorize_vulnerabilities(vulnerabilities)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(vulnerabilities, exploits)
        
        return {
            'metadata': {
                'target': target_domain,
                'scan_date': datetime.now().isoformat(),
                'report_version': '2.0',
                'scanner': 'Elite Web Hunter v2.0'
            },
            'executive_summary': {
                'overview': self._generate_overview(target_domain, stats),
                'key_findings': self._extract_key_findings(vulnerabilities),
                'risk_level': risk_assessment['overall_risk'],
                'recommendations': recommendations['executive']
            },
            'intelligence': intelligence,
            'reconnaissance': {
                'subdomains_found': len(subdomains),
                'live_hosts_found': len(live_hosts),
                'subdomains': subdomains,
                'live_hosts': live_hosts
            },
            'vulnerabilities': {
                'total_count': len(vulnerabilities),
                'by_severity': vuln_categories,
                'details': vulnerabilities
            },
            'exploits': exploits,
            'risk_assessment': risk_assessment,
            'statistics': stats,
            'recommendations': recommendations,
            'appendix': {
                'methodology': self._get_methodology(),
                'tools_used': self._get_tools_used(),
                'references': self._get_references()
            }
        }
        
    def _calculate_statistics(self, vulnerabilities: List[Dict], 
                            subdomains: List[str], live_hosts: List[Dict]) -> Dict[str, Any]:
        """Calculate comprehensive statistics"""
        
        severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0, 'info': 0}
        vuln_types = {}
        
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'info')
            vuln_type = vuln.get('type', 'unknown')
            
            severity_counts[severity] += 1
            vuln_types[vuln_type] = vuln_types.get(vuln_type, 0) + 1
            
        return {
            'total_subdomains': len(subdomains),
            'total_live_hosts': len(live_hosts),
            'total_vulnerabilities': len(vulnerabilities),
            'severity_distribution': severity_counts,
            'vulnerability_types': vuln_types,
            'hosts_with_vulnerabilities': len(set([v.get('url', '').split('/')[2] for v in vulnerabilities if v.get('url')])),
            'scan_coverage': {
                'domains_scanned': len(set([h.get('hostname') for h in live_hosts])),
                'services_detected': sum([len(h.get('services', [])) for h in live_hosts])
            }
        }
        
    def _assess_risk(self, vulnerabilities: List[Dict], exploits: Dict) -> Dict[str, Any]:
        """Comprehensive risk assessment"""
        
        critical_count = len([v for v in vulnerabilities if v.get('severity') == 'critical'])
        high_count = len([v for v in vulnerabilities if v.get('severity') == 'high'])
        
        # Calculate overall risk score
        risk_score = (critical_count * 10 + high_count * 7 + 
                     len([v for v in vulnerabilities if v.get('severity') == 'medium']) * 4)
        
        if risk_score >= 50:
            overall_risk = 'CRITICAL'
            risk_color = '#dc3545'
        elif risk_score >= 25:
            overall_risk = 'HIGH'
            risk_color = '#fd7e14'
        elif risk_score >= 10:
            overall_risk = 'MEDIUM'
            risk_color = '#ffc107'
        else:
            overall_risk = 'LOW'
            risk_color = '#28a745'
            
        return {
            'overall_risk': overall_risk,
            'risk_score': risk_score,
            'risk_color': risk_color,
            'critical_vulnerabilities': critical_count,
            'high_vulnerabilities': high_count,
            'exploit_chains': len(exploits.get('exploit_chains', [])),
            'business_impact': self._assess_business_impact(vulnerabilities),
            'remediation_priority': self._prioritize_remediation(vulnerabilities)
        }
        
    def _assess_business_impact(self, vulnerabilities: List[Dict]) -> Dict[str, str]:
        """Assess business impact of vulnerabilities"""
        
        impacts = {
            'data_breach_risk': 'LOW',
            'service_disruption': 'LOW',
            'reputation_damage': 'LOW',
            'compliance_impact': 'LOW'
        }
        
        for vuln in vulnerabilities:
            vuln_type = vuln.get('type', '')
            severity = vuln.get('severity', '')
            
            if vuln_type in ['sql_injection', 'sensitive_file_exposure'] and severity in ['critical', 'high']:
                impacts['data_breach_risk'] = 'HIGH'
                
            if vuln_type in ['command_injection', 'unprotected_admin_panel'] and severity == 'critical':
                impacts['service_disruption'] = 'HIGH'
                
            if len([v for v in vulnerabilities if v.get('severity') == 'critical']) > 3:
                impacts['reputation_damage'] = 'MEDIUM'
                
        return impacts
        
    def _prioritize_remediation(self, vulnerabilities: List[Dict]) -> List[Dict]:
        """Prioritize vulnerabilities for remediation"""
        
        priority_map = {
            'critical': 1,
            'high': 2,
            'medium': 3,
            'low': 4,
            'info': 5
        }
        
        type_priority = {
            'sql_injection': 1,
            'command_injection': 1,
            'unprotected_admin_panel': 1,
            'stored_xss': 2,
            'reflected_xss': 3,
            'sensitive_file_exposure': 2
        }
        
        prioritized = []
        for vuln in vulnerabilities:
            severity_score = priority_map.get(vuln.get('severity', 'info'), 5)
            type_score = type_priority.get(vuln.get('type', ''), 5)
            
            priority_score = (severity_score + type_score) / 2
            
            prioritized.append({
                'vulnerability': vuln,
                'priority_score': priority_score,
                'priority_level': 'IMMEDIATE' if priority_score <= 1.5 else 
                               'HIGH' if priority_score <= 2.5 else 
                               'MEDIUM' if priority_score <= 3.5 else 'LOW'
            })
            
        return sorted(prioritized, key=lambda x: x['priority_score'])
        
    def _categorize_vulnerabilities(self, vulnerabilities: List[Dict]) -> Dict[str, List[Dict]]:
        """Categorize vulnerabilities by severity"""
        
        categories = {
            'critical': [],
            'high': [],
            'medium': [],
            'low': [],
            'info': []
        }
        
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'info')
            categories[severity].append(vuln)
            
        return categories
        
    def _generate_recommendations(self, vulnerabilities: List[Dict], exploits: Dict) -> Dict[str, List[str]]:
        """Generate recommendations based on findings"""
        
        executive_recommendations = [
            "Implement a comprehensive Web Application Firewall (WAF)",
            "Establish regular security testing and code review processes",
            "Create an incident response plan for security breaches",
            "Invest in security training for development team"
        ]
        
        technical_recommendations = []
        
        # Type-specific recommendations
        vuln_types = set([v.get('type') for v in vulnerabilities])
        
        if 'sql_injection' in vuln_types:
            technical_recommendations.extend([
                "Implement parameterized queries and prepared statements",
                "Use ORM frameworks with built-in SQL injection protection",
                "Validate and sanitize all user inputs"
            ])
            
        if 'xss' in [v.get('type') for v in vulnerabilities]:
            technical_recommendations.extend([
                "Implement Content Security Policy (CSP) headers",
                "Use output encoding for all user-generated content",
                "Validate and sanitize user inputs on both client and server side"
            ])
            
        if 'weak_credentials' in vuln_types:
            technical_recommendations.extend([
                "Enforce strong password policies",
                "Implement multi-factor authentication (MFA)",
                "Use secure password hashing algorithms (bcrypt, Argon2)"
            ])
            
        immediate_actions = [
            f"Fix {len([v for v in vulnerabilities if v.get('severity') == 'critical'])} critical vulnerabilities immediately",
            "Change all default credentials",
            "Update all software components to latest versions",
            "Enable security logging and monitoring"
        ]
        
        return {
            'executive': executive_recommendations,
            'technical': technical_recommendations,
            'immediate': immediate_actions
        }
        
    def _extract_key_findings(self, vulnerabilities: List[Dict]) -> List[str]:
        """Extract key findings for executive summary"""
        
        findings = []
        
        critical_count = len([v for v in vulnerabilities if v.get('severity') == 'critical'])
        high_count = len([v for v in vulnerabilities if v.get('severity') == 'high'])
        
        if critical_count > 0:
            findings.append(f"{critical_count} critical security vulnerabilities requiring immediate attention")
            
        if high_count > 0:
            findings.append(f"{high_count} high-severity vulnerabilities that could lead to system compromise")
            
        # Check for specific high-impact vulnerabilities
        vuln_types = [v.get('type') for v in vulnerabilities]
        
        if 'sql_injection' in vuln_types:
            findings.append("SQL injection vulnerabilities allowing potential database compromise")
            
        if 'unprotected_admin_panel' in vuln_types:
            findings.append("Unprotected administrative interfaces accessible without authentication")
            
        if 'sensitive_file_exposure' in vuln_types:
            findings.append("Sensitive files and configuration data exposed to unauthorized access")
            
        if not findings:
            findings.append("No critical security vulnerabilities identified during assessment")
            
        return findings
        
    def _generate_overview(self, target_domain: str, stats: Dict) -> str:
        """Generate executive overview"""
        
        return f"""
Elite Web Hunter conducted a comprehensive security assessment of {target_domain} and its associated infrastructure. 
The assessment identified {stats['total_subdomains']} subdomains, {stats['total_live_hosts']} live hosts, and 
{stats['total_vulnerabilities']} security vulnerabilities across the target environment.

The assessment covered all major OWASP Top 10 vulnerability categories and utilized advanced AI-enhanced 
testing methodologies to ensure comprehensive coverage and accurate results.
        """.strip()
        
    async def _generate_json_report(self, report_data: Dict, file_path: str):
        """Generate JSON format report"""
        
        with open(file_path, 'w') as f:
            json.dump(report_data, f, indent=2, default=str)
            
    async def _generate_html_report(self, report_data: Dict, file_path: str):
        """Generate comprehensive HTML report"""
        
        html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Elite Security Assessment Report - {{ metadata.target }}</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; background: white; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px 10px 0 0; }
        .header h1 { margin: 0; font-size: 2.5em; }
        .header .subtitle { font-size: 1.2em; opacity: 0.9; margin-top: 10px; }
        .content { padding: 30px; }
        .section { margin-bottom: 40px; }
        .section h2 { color: #333; border-bottom: 3px solid #667eea; padding-bottom: 10px; }
        .risk-badge { display: inline-block; padding: 8px 16px; border-radius: 25px; font-weight: bold; text-transform: uppercase; }
        .risk-critical { background: #dc3545; color: white; }
        .risk-high { background: #fd7e14; color: white; }
        .risk-medium { background: #ffc107; color: black; }
        .risk-low { background: #28a745; color: white; }
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin: 20px 0; }
        .stat-card { background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 4px solid #667eea; }
        .stat-card h3 { margin: 0 0 10px 0; color: #333; }
        .stat-card .number { font-size: 2em; font-weight: bold; color: #667eea; }
        .vuln-item { background: #f8f9fa; margin: 10px 0; padding: 15px; border-radius: 8px; border-left: 4px solid #ccc; }
        .vuln-critical { border-left-color: #dc3545; }
        .vuln-high { border-left-color: #fd7e14; }
        .vuln-medium { border-left-color: #ffc107; }
        .vuln-low { border-left-color: #28a745; }
        .recommendations { background: #e7f3ff; padding: 20px; border-radius: 8px; border-left: 4px solid #0066cc; }
        .footer { background: #333; color: white; padding: 20px; text-align: center; border-radius: 0 0 10px 10px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Elite Security Assessment Report</h1>
            <div class="subtitle">Target: {{ metadata.target }} | Date: {{ metadata.scan_date[:10] }}</div>
            <div style="margin-top: 20px;">
                <span class="risk-badge risk-{{ risk_assessment.overall_risk.lower() }}">
                    Overall Risk: {{ risk_assessment.overall_risk }}
                </span>
            </div>
        </div>
        
        <div class="content">
            <!-- Executive Summary -->
            <div class="section">
                <h2>📋 Executive Summary</h2>
                <p>{{ executive_summary.overview }}</p>
                
                <h3>Key Findings:</h3>
                <ul>
                    {% for finding in executive_summary.key_findings %}
                    <li>{{ finding }}</li>
                    {% endfor %}
                </ul>
                
                <div class="recommendations">
                    <h3>🎯 Executive Recommendations:</h3>
                    <ul>
                        {% for rec in recommendations.executive %}
                        <li>{{ rec }}</li>
                        {% endfor %}
                    </ul>
                </div>
            </div>
            
            <!-- Statistics -->
            <div class="section">
                <h2>📊 Assessment Statistics</h2>
                <div class="stats-grid">
                    <div class="stat-card">
                        <h3>Subdomains Discovered</h3>
                        <div class="number">{{ statistics.total_subdomains }}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Live Hosts Found</h3>
                        <div class="number">{{ statistics.total_live_hosts }}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Total Vulnerabilities</h3>
                        <div class="number">{{ statistics.total_vulnerabilities }}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Critical Issues</h3>
                        <div class="number" style="color: #dc3545;">{{ statistics.severity_distribution.critical }}</div>
                    </div>
                </div>
            </div>
            
            <!-- Vulnerability Summary -->
            <div class="section">
                <h2>⚡ Vulnerability Summary</h2>
                
                <h3>Critical Vulnerabilities ({{ vulnerabilities.by_severity.critical|length }}):</h3>
                {% for vuln in vulnerabilities.by_severity.critical %}
                <div class="vuln-item vuln-critical">
                    <strong>{{ vuln.type.replace('_', ' ').title() }}</strong><br>
                    <strong>URL:</strong> {{ vuln.url }}<br>
                    <strong>Description:</strong> {{ vuln.description }}<br>
                    <strong>Impact:</strong> {{ vuln.impact }}
                </div>
                {% endfor %}
                
                <h3>High Severity Vulnerabilities ({{ vulnerabilities.by_severity.high|length }}):</h3>
                {% for vuln in vulnerabilities.by_severity.high %}
                <div class="vuln-item vuln-high">
                    <strong>{{ vuln.type.replace('_', ' ').title() }}</strong><br>
                    <strong>URL:</strong> {{ vuln.url }}<br>
                    <strong>Description:</strong> {{ vuln.description }}
                </div>
                {% endfor %}
            </div>
            
            <!-- Remediation -->
            <div class="section">
                <h2>🔧 Remediation Recommendations</h2>
                
                <div class="recommendations">
                    <h3>🚨 Immediate Actions Required:</h3>
                    <ul>
                        {% for action in recommendations.immediate %}
                        <li>{{ action }}</li>
                        {% endfor %}
                    </ul>
                </div>
                
                <h3>Technical Recommendations:</h3>
                <ul>
                    {% for rec in recommendations.technical %}
                    <li>{{ rec }}</li>
                    {% endfor %}
                </ul>
            </div>
            
            <!-- Methodology -->
            <div class="section">
                <h2>🔬 Assessment Methodology</h2>
                <p>This assessment was conducted using Elite Web Hunter v2.0, an AI-enhanced security testing framework that combines:</p>
                <ul>
                    <li>Advanced subdomain enumeration techniques</li>
                    <li>Comprehensive OWASP Top 10 vulnerability testing</li>
                    <li>AI-powered exploit analysis and classification</li>
                    <li>Professional security reporting</li>
                </ul>
            </div>
        </div>
        
        <div class="footer">
            <p>Generated by Elite Web Hunter v2.0 | {{ metadata.scan_date }}</p>
            <p>🚀 AI-Powered Security Testing Framework</p>
        </div>
    </div>
</body>
</html>
        """
        
        template = Template(html_template)
        html_content = template.render(**report_data)
        
        with open(file_path, 'w') as f:
            f.write(html_content)
            
    async def _generate_executive_summary(self, report_data: Dict, file_path: str):
        """Generate executive summary report"""
        
        exec_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Executive Summary - {{ metadata.target }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: white; }
        .header { text-align: center; border-bottom: 2px solid #333; padding-bottom: 20px; margin-bottom: 30px; }
        .risk-summary { background: #f0f0f0; padding: 20px; border-left: 5px solid {{ risk_assessment.risk_color }}; margin: 20px 0; }
        .key-metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin: 30px 0; }
        .metric { text-align: center; padding: 15px; background: #f8f9fa; border-radius: 8px; }
        .metric .number { font-size: 2em; font-weight: bold; color: #333; }
        .recommendations { background: #e8f4f8; padding: 20px; border-radius: 8px; margin: 20px 0; }
    </style>
</head>
<body>
    <div class="header">
        <h1>Security Assessment Executive Summary</h1>
        <h2>{{ metadata.target }}</h2>
        <p>Assessment Date: {{ metadata.scan_date[:10] }}</p>
    </div>
    
    <div class="risk-summary">
        <h2>Overall Risk Level: {{ risk_assessment.overall_risk }}</h2>
        <p>{{ executive_summary.overview }}</p>
    </div>
    
    <div class="key-metrics">
        <div class="metric">
            <div class="number">{{ statistics.total_vulnerabilities }}</div>
            <div>Total Vulnerabilities</div>
        </div>
        <div class="metric">
            <div class="number" style="color: #dc3545;">{{ statistics.severity_distribution.critical }}</div>
            <div>Critical Issues</div>
        </div>
        <div class="metric">
            <div class="number">{{ statistics.total_live_hosts }}</div>
            <div>Live Hosts</div>
        </div>
    </div>
    
    <h2>Key Findings:</h2>
    <ul>
        {% for finding in executive_summary.key_findings %}
        <li>{{ finding }}</li>
        {% endfor %}
    </ul>
    
    <div class="recommendations">
        <h2>Executive Recommendations:</h2>
        <ol>
            {% for rec in recommendations.executive %}
            <li>{{ rec }}</li>
            {% endfor %}
        </ol>
    </div>
    
    <p><em>This executive summary provides a high-level overview. Please refer to the detailed technical report for comprehensive findings and remediation guidance.</em></p>
</body>
</html>
        """
        
        template = Template(exec_template)
        html_content = template.render(**report_data)
        
        with open(file_path, 'w') as f:
            f.write(html_content)
            
    async def _generate_technical_report(self, report_data: Dict, file_path: str):
        """Generate detailed technical report"""
        
        tech_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Technical Security Report - {{ metadata.target }}</title>
    <style>
        body { font-family: 'Courier New', monospace; margin: 20px; background: #1e1e1e; color: #d4d4d4; }
        .header { color: #4ec9b0; border-bottom: 2px solid #4ec9b0; padding-bottom: 10px; }
        .section { margin: 30px 0; }
        .vuln-detail { background: #252526; padding: 15px; margin: 10px 0; border-radius: 5px; border-left: 4px solid #007acc; }
        .critical { border-left-color: #f44747; }
        .high { border-left-color: #ff8c00; }
        .medium { border-left-color: #ffcc02; }
        .code { background: #1e1e1e; padding: 10px; border: 1px solid #464647; border-radius: 3px; font-family: 'Courier New', monospace; }
        pre { white-space: pre-wrap; word-wrap: break-word; }
    </style>
</head>
<body>
    <div class="header">
        <h1>═══════════════════════════════════════════════════════════</h1>
        <h1>        ELITE WEB HUNTER - TECHNICAL REPORT</h1>
        <h1>═══════════════════════════════════════════════════════════</h1>
        <p>Target: {{ metadata.target }} | Date: {{ metadata.scan_date }}</p>
    </div>
    
    <div class="section">
        <h2>🔍 RECONNAISSANCE RESULTS</h2>
        <p>Subdomains Discovered: {{ reconnaissance.subdomains_found }}</p>
        <p>Live Hosts Identified: {{ reconnaissance.live_hosts_found }}</p>
        
        <h3>Subdomain Enumeration:</h3>
        <div class="code">
            {% for subdomain in reconnaissance.subdomains %}
            {{ subdomain }}
            {% endfor %}
        </div>
    </div>
    
    <div class="section">
        <h2>⚡ VULNERABILITY DETAILS</h2>
        
        {% for vuln in vulnerabilities.details %}
        <div class="vuln-detail {{ vuln.severity }}">
            <h3>{{ vuln.type.replace('_', ' ').title() }} [{{ vuln.severity.upper() }}]</h3>
            <p><strong>URL:</strong> {{ vuln.url }}</p>
            <p><strong>Description:</strong> {{ vuln.description }}</p>
            <p><strong>Impact:</strong> {{ vuln.impact }}</p>
            {% if vuln.payload %}
            <p><strong>Payload:</strong></p>
            <div class="code">{{ vuln.payload }}</div>
            {% endif %}
            <p><strong>Remediation:</strong> {{ vuln.remediation }}</p>
        </div>
        {% endfor %}
    </div>
    
    <div class="section">
        <h2>🔧 TECHNICAL RECOMMENDATIONS</h2>
        <ol>
            {% for rec in recommendations.technical %}
            <li>{{ rec }}</li>
            {% endfor %}
        </ol>
    </div>
    
    <div class="section">
        <h2>📊 DETAILED STATISTICS</h2>
        <pre>
Vulnerability Distribution:
  Critical: {{ statistics.severity_distribution.critical }}
  High:     {{ statistics.severity_distribution.high }}
  Medium:   {{ statistics.severity_distribution.medium }}
  Low:      {{ statistics.severity_distribution.low }}
  Info:     {{ statistics.severity_distribution.info }}

Coverage:
  Domains Scanned: {{ statistics.scan_coverage.domains_scanned }}
  Services Detected: {{ statistics.scan_coverage.services_detected }}
  Hosts with Vulnerabilities: {{ statistics.hosts_with_vulnerabilities }}
        </pre>
    </div>
</body>
</html>
        """
        
        template = Template(tech_template)
        html_content = template.render(**report_data)
        
        with open(file_path, 'w') as f:
            f.write(html_content)
            
    def _get_methodology(self) -> str:
        """Get assessment methodology description"""
        
        return """
Elite Web Hunter employs a comprehensive multi-phase security testing methodology:

1. Intelligence Gathering - OSINT collection, DNS enumeration, technology fingerprinting
2. Subdomain Enumeration - Multiple techniques including brute force, certificate transparency, APIs
3. Live Host Discovery - Service detection, technology stack identification
4. OWASP Top 10 Testing - Comprehensive vulnerability testing covering all major categories
5. AI-Enhanced Analysis - Machine learning-powered exploit analysis and risk assessment
6. Professional Reporting - Executive and technical documentation with actionable recommendations
        """
        
    def _get_tools_used(self) -> List[str]:
        """Get list of tools and techniques used"""
        
        return [
            "Elite Web Hunter v2.0 (Primary Scanner)",
            "Advanced Subdomain Enumeration Engine",
            "AI-Powered Vulnerability Classifier",
            "OWASP Top 10 Testing Suite",
            "Certificate Transparency Monitoring",
            "Professional Report Generator"
        ]
        
    def _get_references(self) -> List[str]:
        """Get security references and standards"""
        
        return [
            "OWASP Top 10 2021 - https://owasp.org/Top10/",
            "NIST Cybersecurity Framework - https://www.nist.gov/cyberframework",
            "CWE Top 25 - https://cwe.mitre.org/top25/",
            "SANS Top 20 Critical Controls - https://www.sans.org/critical-security-controls/",
            "CVE Database - https://cve.mitre.org/"
        ]
