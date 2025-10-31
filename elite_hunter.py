#!/usr/bin/env python3
"""
Elite Web Hunter v3.0 - Professional Security Testing Framework
Advanced Penetration Testing with Human-Like Intelligence
Educational and Ethical Penetrati
on Testing Tool
"""

import asyncio
import argparse
import sys
import time
import aiohttp
from datetime import datetime
from pathlib import Path
import logging

# Import core modules
from core.banner import display_banner
from core.logger import setup_logger
from core.config import Config

# Import enhanced modules
from intelligence.reconnaissance import ReconEngine, EnhancedIntelligence
from intelligence.professional_recon import ProfessionalReconEngine
from modules.form_analyzer import AdvancedFormAnalyzer
from modules.legacy_detector import LegacySoftwareDetector
from modules.cve_checker import EnhancedCVEChecker
from modules.advanced_automation import AdvancedAutomationEngine
from modules.professional_bypass import ProfessionalBypassEngine
from exploits.owasp_hunter import OWASPHunter
from reports.generator import ReportGenerator

class EliteWebHunter:
    """Elite Web Hunter v3.0 - Professional Security Testing Framework with Human-Like Intelligence"""
    
    def __init__(self):
        self.logger = None
        self.config = Config()
        self.start_time = None
        
    async def initialize(self):
        """Initialize the Elite Web Hunter"""
        # Setup logging
        self.logger = setup_logger()
        
        # Display professional banner
        display_banner()
        
        self.logger.info("Elite Web Hunter v3.0 - Professional Framework Initialized")
        
    async def comprehensive_security_assessment(self, target_domain: str) -> dict:
        """Comprehensive security assessment with 8 advanced phases"""
        
        self.start_time = datetime.now()
        self.logger.info(f"Starting comprehensive security assessment for: {target_domain}")
        
        assessment_results = {
            'target': target_domain,
            'scan_id': f"EWH_{int(time.time())}",
            'start_time': self.start_time.isoformat(),
            'phases': {}
        }
        
        # Initialize aiohttp session for all modules
        async with aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={'User-Agent': 'Elite Web Hunter v3.0'}
        ) as session:
            try:
                # Phase 1: Enhanced Intelligence Gathering with Google Dorking
                self.logger.info("Phase 1: Enhanced Intelligence Gathering with Professional Dorking")
                enhanced_intelligence = EnhancedIntelligence(session)
                enhanced_intel_results = await enhanced_intelligence.comprehensive_intelligence_gathering(target_domain)
                
                # Professional reconnaissance with enhanced dorking
                professional_recon = ProfessionalReconEngine()
                recon_results = await professional_recon.comprehensive_reconnaissance(target_domain)
                
                # Use existing reconnaissance as fallback
                recon_engine = ReconEngine()
                basic_recon = await recon_engine.gather_intelligence(target_domain)
                
                # Combine all reconnaissance data
                combined_recon = {
                    'enhanced_intelligence': enhanced_intel_results,
                    'professional_reconnaissance': recon_results,
                    'basic_reconnaissance': basic_recon
                }
                assessment_results['phases']['intelligence_gathering'] = combined_recon
                
                # Phase 2: Advanced Automation Tool Integration
                self.logger.info("Phase 2: Advanced Automation Tool Integration")
                automation_engine = AdvancedAutomationEngine()
                automation_results = await automation_engine.comprehensive_automation_scan(target_domain)
                assessment_results['phases']['automation_tools'] = automation_results
                
                # Phase 3: Legacy Software Detection
                self.logger.info("Phase 3: Legacy Software and Vulnerability Detection")
                legacy_detector = LegacySoftwareDetector(session)
                legacy_results = await legacy_detector.detect_legacy_software(target_domain)
                assessment_results['phases']['legacy_detection'] = legacy_results
                
                # Phase 4: CVE Analysis and Threat Assessment
                self.logger.info("Phase 4: CVE Analysis and Real-Time Threat Assessment")
                cve_checker = EnhancedCVEChecker(session)
                technologies = recon_results.get('technologies', {})
                if 'automation_tools' in assessment_results['phases']:
                    automation_tech = assessment_results['phases']['automation_tools'].get('detailed_results', {}).get('whatweb', {})
                    if 'technologies' in automation_tech:
                        for tech in automation_tech['technologies']:
                            tech_name = tech.get('name', '')
                            if tech_name:
                                technologies[tech_name.lower()] = tech.get('version', '')
                
                cve_results = await cve_checker.generate_cve_report(target_domain, technologies)
                assessment_results['phases']['cve_analysis'] = cve_results
                
                # Phase 5: Advanced Form Analysis
                self.logger.info("Phase 5: Advanced Form Analysis and Input Validation Testing")
                form_analyzer = AdvancedFormAnalyzer(session)
                
                # Get discovered URLs from reconnaissance
                target_urls = [f"http://{target_domain}"]
                if 'subdomains' in recon_results:
                    target_urls.extend([f"http://{sub}" for sub in recon_results['subdomains'][:5]])
                
                form_results = await form_analyzer.discover_and_analyze_forms(target_domain)
                assessment_results['phases']['form_analysis'] = form_results
                
                # Phase 6: Professional Bypass Techniques
                self.logger.info("Phase 6: Professional Bypass Techniques and Evasion Testing")
                bypass_engine = ProfessionalBypassEngine()
                discovered_forms = form_results if isinstance(form_results, list) else []
                bypass_results = await bypass_engine.comprehensive_bypass_testing(
                    f"http://{target_domain}", discovered_forms
                )
                assessment_results['phases']['bypass_techniques'] = bypass_results
                
                # Phase 7: OWASP Top 10 Testing
                self.logger.info("Phase 7: OWASP Top 10 Vulnerability Testing")
                
                # Create OWASP Hunter with proper session management
                async with aiohttp.ClientSession() as owasp_session:
                    owasp_hunter = OWASPHunter()
                    owasp_hunter.session = owasp_session  # Set the session
                    
                    # Simulate live_hosts for demonstration
                    live_hosts = [{'hostname': target_domain}]
                    owasp_vulnerabilities = await owasp_hunter.hunt_vulnerabilities(live_hosts)
                    
                    # Structure OWASP results properly
                    owasp_results = {
                        'vulnerabilities': owasp_vulnerabilities,
                        'total_tests': len(live_hosts) * 10,
                        'hosts_tested': len(live_hosts)
                    }
                    assessment_results['phases']['owasp_testing'] = owasp_results
                
                # Phase 8: Professional Report Generation and Risk Assessment
                self.logger.info("Phase 8: Professional Report Generation and Risk Assessment")
                end_time = datetime.now()
                assessment_results['end_time'] = end_time.isoformat()
                assessment_results['scan_duration'] = str(end_time - self.start_time)
            
                # Generate comprehensive reports
                report_generator = ReportGenerator()
                
                # Prepare data for report generation
                mock_vulnerabilities = []
                mock_exploits = {}
                mock_live_hosts = [{'hostname': target_domain}]
                mock_subdomains = [target_domain]
                output_dir = f"results_{target_domain.replace('.', '_')}"
                
                # Extract intelligence from assessment results
                intelligence = assessment_results.get('phases', {}).get('intelligence_gathering', {})
                
                report_paths = await report_generator.generate_report(
                    target_domain, 
                    intelligence,  # Pass intelligence, not assessment_results
                    mock_subdomains,
                    mock_live_hosts,
                    mock_vulnerabilities,
                    mock_exploits,
                    output_dir
                )
                assessment_results['reports'] = report_paths
                
                # Calculate overall risk score
                risk_assessment = self._calculate_risk_score(assessment_results)
                assessment_results['risk_assessment'] = risk_assessment
                
                self.logger.info(f"Comprehensive security assessment completed successfully")
                self.logger.info(f"Overall Risk Level: {risk_assessment['risk_level']}")
                self.logger.info(f"Risk Score: {risk_assessment['risk_score']}/100")
                
                return assessment_results
                
            except Exception as e:
                self.logger.error(f"Error during security assessment: {e}")
                raise
    
    def _calculate_risk_score(self, results: dict) -> dict:
        """Calculate overall risk score based on findings"""
        
        risk_score = 0
        findings = []
        
        # Analyze each phase for risk factors
        phases = results.get('phases', {})
        
        # CVE Analysis risks
        if 'cve_analysis' in phases:
            cve_data = phases['cve_analysis']
            critical_cves = len([cve for cve in cve_data.get('matched_cves', []) if cve.get('severity') == 'critical'])
            high_cves = len([cve for cve in cve_data.get('matched_cves', []) if cve.get('severity') == 'high'])
            
            risk_score += critical_cves * 25
            risk_score += high_cves * 15
            
            if critical_cves > 0:
                findings.append(f"{critical_cves} critical CVE(s) identified")
            if high_cves > 0:
                findings.append(f"{high_cves} high severity CVE(s) identified")
        
        # Legacy software risks
        if 'legacy_detection' in phases:
            legacy_data = phases['legacy_detection']
            eol_software = len(legacy_data.get('eol_software', []))
            risk_score += eol_software * 10
            
            if eol_software > 0:
                findings.append(f"{eol_software} end-of-life software component(s)")
        
        # Form analysis risks
        if 'form_analysis' in phases:
            form_data = phases['form_analysis']
            vulnerable_forms = len([form for form in form_data.get('analyzed_forms', []) if form.get('vulnerabilities')])
            risk_score += vulnerable_forms * 8
            
            if vulnerable_forms > 0:
                findings.append(f"{vulnerable_forms} vulnerable form(s) detected")
        
        # Bypass techniques risks
        if 'bypass_techniques' in phases:
            bypass_data = phases['bypass_techniques']
            total_bypasses = sum(len(bypasses) for bypasses in bypass_data.values() if isinstance(bypasses, list))
            risk_score += total_bypasses * 15
            
            if total_bypasses > 0:
                findings.append(f"{total_bypasses} successful bypass technique(s)")
        
        # Automation tool findings
        if 'automation_tools' in phases:
            automation_data = phases['automation_tools']
            nuclei_vulns = len(automation_data.get('detailed_results', {}).get('nuclei', {}).get('vulnerabilities', []))
            open_ports = len(automation_data.get('detailed_results', {}).get('nmap', {}).get('open_ports', []))
            
            risk_score += nuclei_vulns * 10
            risk_score += min(open_ports * 2, 20)  # Cap port risk
            
            if nuclei_vulns > 0:
                findings.append(f"{nuclei_vulns} vulnerability(ies) found by automated tools")
            if open_ports > 5:
                findings.append(f"{open_ports} open ports detected")
        
        # Professional reconnaissance risks
        if 'professional_reconnaissance' in phases:
            recon_data = phases['professional_reconnaissance']
            google_intel = recon_data.get('google_intelligence', {})
            
            exposed_files = len(google_intel.get('exposed_files', []))
            sensitive_dirs = len(google_intel.get('sensitive_directories', []))
            info_leaks = len(google_intel.get('information_leaks', []))
            
            risk_score += exposed_files * 5
            risk_score += sensitive_dirs * 8
            risk_score += info_leaks * 12
            
            if exposed_files > 0:
                findings.append(f"{exposed_files} exposed file(s) found via Google dorking")
            if sensitive_dirs > 0:
                findings.append(f"{sensitive_dirs} sensitive directory(ies) discovered")
            if info_leaks > 0:
                findings.append(f"{info_leaks} information leak(s) identified")
        
        # OWASP testing risks
        if 'owasp_testing' in phases:
            owasp_data = phases['owasp_testing']
            owasp_vulns = len(owasp_data.get('vulnerabilities', []))
            risk_score += owasp_vulns * 12
            
            if owasp_vulns > 0:
                findings.append(f"{owasp_vulns} OWASP vulnerability(ies) identified")
        
        # Determine risk level
        if risk_score >= 80:
            risk_level = "Critical"
        elif risk_score >= 60:
            risk_level = "High"
        elif risk_score >= 40:
            risk_level = "Medium"
        elif risk_score >= 20:
            risk_level = "Low"
        else:
            risk_level = "Minimal"
        
        return {
            'risk_score': min(risk_score, 100),  # Cap at 100
            'risk_level': risk_level,
            'key_findings': findings,
            'recommendations': self._generate_recommendations(risk_level, findings)
        }
    
    def _generate_recommendations(self, risk_level: str, findings: list) -> list:
        """Generate security recommendations based on risk assessment"""
        
        recommendations = []
        
        if risk_level in ["Critical", "High"]:
            recommendations.extend([
                "Immediately patch all critical and high severity vulnerabilities",
                "Implement comprehensive vulnerability management program",
                "Conduct immediate security review of all identified issues",
                "Consider engaging professional security consultants",
                "Implement emergency incident response procedures"
            ])
        
        if any("CVE" in finding for finding in findings):
            recommendations.append("Update all software components to latest stable versions")
        
        if any("end-of-life" in finding for finding in findings):
            recommendations.append("Migrate from end-of-life software to supported alternatives")
        
        if any("form" in finding for finding in findings):
            recommendations.extend([
                "Implement proper input validation and sanitization",
                "Add CSRF protection to all forms",
                "Review and strengthen authentication mechanisms"
            ])
        
        if any("bypass" in finding for finding in findings):
            recommendations.extend([
                "Implement advanced Web Application Firewall (WAF)",
                "Review and strengthen access controls",
                "Implement multi-layer security defense"
            ])
        
        if any("Google dorking" in finding for finding in findings):
            recommendations.extend([
                "Review and restrict public file exposure",
                "Implement proper robots.txt configuration",
                "Audit search engine indexing policies"
            ])
        
        if any("open ports" in finding for finding in findings):
            recommendations.extend([
                "Close unnecessary network services",
                "Implement network segmentation",
                "Review firewall configurations"
            ])
        
        if any("OWASP" in finding for finding in findings):
            recommendations.append("Address OWASP Top 10 vulnerabilities systematically")
        
        # General recommendations
        recommendations.extend([
            "Implement regular security scanning and monitoring",
            "Establish security incident response plan",
            "Provide security awareness training for development teams",
            "Implement defense-in-depth security strategies",
            "Conduct regular penetration testing"
        ])
        
        return recommendations

async def main():
    """Main entry point"""
    
    parser = argparse.ArgumentParser(
        description="Elite Web Hunter v3.0 - Professional Security Testing Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Professional Penetration Testing Framework with Human-Like Intelligence

Features:
  • Google Dorking and OSINT
  • Advanced Automation Tool Integration (Nuclei, Nmap, Gobuster, etc.)
  • Professional Bypass Techniques
  • Real CVE Database Integration
  • Comprehensive Form Analysis
  • Legacy Software Detection
  • Professional Reporting

Examples:
  python3 elite_hunter.py example.com
  python3 elite_hunter.py --target university.edu
  python3 elite_hunter.py company.com --output custom_report
        """
    )
    
    parser.add_argument(
        'target',
        nargs='?',
        help='Target domain to assess (e.g., example.com)'
    )
    
    parser.add_argument(
        '--target', '-t',
        dest='target_alt',
        help='Alternative way to specify target domain'
    )
    
    parser.add_argument(
        '--output', '-o',
        default='elite_hunter_report',
        help='Output report prefix (default: elite_hunter_report)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )
    
    args = parser.parse_args()
    
    # Determine target
    target_domain = args.target or args.target_alt
    
    if not target_domain:
        parser.print_help()
        print("\nError: Please specify a target domain")
        print("Example: python3 elite_hunter.py example.com")
        sys.exit(1)
    
    # Clean target domain
    target_domain = target_domain.replace('http://', '').replace('https://', '').strip('/')
    
    try:
        # Initialize Elite Web Hunter
        hunter = EliteWebHunter()
        await hunter.initialize()
        
        # Run comprehensive security assessment
        results = await hunter.comprehensive_security_assessment(target_domain)
        
        print("\n" + "="*80)
        print("ELITE WEB HUNTER v3.0 - SECURITY ASSESSMENT COMPLETE")
        print("="*80)
        print(f"Target: {target_domain}")
        print(f"Scan ID: {results['scan_id']}")
        print(f"Duration: {results['scan_duration']}")
        print(f"Risk Level: {results['risk_assessment']['risk_level']}")
        print(f"Risk Score: {results['risk_assessment']['risk_score']}/100")
        print("\nKey Findings:")
        for finding in results['risk_assessment']['key_findings']:
            print(f"  • {finding}")
        
        print("\nGenerated Reports:")
        for report_type, report_path in results.get('reports', {}).items():
            print(f"  • {report_type.title()}: {report_path}")
        
        print("\nSecurity Recommendations:")
        for recommendation in results['risk_assessment']['recommendations'][:5]:
            print(f"  • {recommendation}")
        
        print("\nAssessment completed successfully!")
        
    except KeyboardInterrupt:
        print("\nAssessment interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())

import sys
import os
import asyncio
import argparse
from datetime import datetime
import json
import aiohttp

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.engine import EliteEngine
from core.banner import show_banner
from core.config import Config
from core.logger import setup_logger
from intelligence.reconnaissance import ReconEngine
from exploits.owasp_hunter import OWASPHunter
from reports.generator import ReportGenerator
from modules.form_analyzer import AdvancedFormAnalyzer
from modules.legacy_detector import LegacySoftwareDetector
from modules.cve_checker import EnhancedCVEChecker

class EliteWebHunter:
    """Main Elite Web Hunter Framework"""
    
    def __init__(self):
        self.config = Config()
        self.logger = setup_logger()
        self.engine = EliteEngine()
        self.recon = ReconEngine()
        self.owasp_hunter = OWASPHunter()
        self.report_gen = ReportGenerator()
        
    async def hunt(self, target_domain, output_dir="results"):
        """Advanced hunting with comprehensive analysis"""
        
        try:
            show_banner()
            
            self.logger.info(f"🎯 Starting Elite Web Hunter scan on: {target_domain}")
            self.logger.info(f"📂 Output directory: {output_dir}")
            
            # Create session for advanced modules
            connector = aiohttp.TCPConnector(limit=100, limit_per_host=30)
            session = aiohttp.ClientSession(connector=connector)
            
            try:
                # Initialize advanced modules
                form_analyzer = AdvancedFormAnalyzer(session)
                legacy_detector = LegacySoftwareDetector(session)
                cve_checker = EnhancedCVEChecker(session)
                
                # Phase 1: Enhanced Reconnaissance
                self.logger.info("🔍 Phase 1: Enhanced Reconnaissance")
                
                # Gather intelligence
                intelligence = await self.recon.gather_intelligence(target_domain)
                
                # Enumerate subdomains 
                subdomains = await self.recon.enumerate_subdomains(target_domain)
                
                # Discover live hosts
                live_hosts = await self.recon.discover_live_hosts(subdomains)
                
                # Create comprehensive recon results
                recon_results = {
                    'intelligence': intelligence,
                    'subdomains': subdomains,
                    'live_hosts': live_hosts,
                    'technologies': intelligence.get('technologies', {}),
                    'target_info': intelligence.get('domain_info', {})
                }
                
                # Phase 2: Technology Detection & Legacy Analysis
                self.logger.info("🕰️ Phase 2: Legacy Software Detection")
                technologies = recon_results.get('technologies', {})
                legacy_findings = await legacy_detector.detect_legacy_software(target_domain)
                
                # Phase 3: CVE Analysis
                self.logger.info("🛡️ Phase 3: CVE Vulnerability Analysis")
                cve_report = await cve_checker.generate_cve_report(target_domain, technologies)
                
                # Phase 4: Advanced Form Analysis
                self.logger.info("📝 Phase 4: Advanced Form Analysis")
                form_findings = await form_analyzer.discover_and_analyze_forms(target_domain)
                
                # Phase 5: OWASP Top 10 Testing
                self.logger.info("⚡ Phase 5: OWASP Top 10 Testing")
                
                # Test using the live hosts with proper session
                async with aiohttp.ClientSession() as owasp_session:
                    self.owasp_hunter.session = owasp_session
                    owasp_vulnerabilities = await self.owasp_hunter.hunt_vulnerabilities(live_hosts)
                
                owasp_results = {
                    'vulnerabilities': owasp_vulnerabilities,
                    'total_tests': len(live_hosts) * 10,  # Approximate
                    'hosts_tested': len(live_hosts)
                }
                
                # Phase 6: Comprehensive Reporting
                self.logger.info("📊 Phase 6: Generating Comprehensive Reports")
                
                # Generate reports using existing method
                report_result = await self.report_gen.generate_report(
                    target_domain, 
                    recon_results.get('intelligence', {}),
                    recon_results.get('subdomains', []),
                    recon_results.get('live_hosts', []),
                    owasp_results.get('vulnerabilities', []),
                    {},  # exploits placeholder
                    output_dir
                )
                
                # Create summary for display
                comprehensive_results = {
                    'scan_info': {
                        'target': target_domain,
                        'scan_date': datetime.now().isoformat(),
                        'scanner_version': '2.0.0'
                    },
                    'reconnaissance': recon_results,
                    'legacy_software': {
                        'total_findings': len(legacy_findings),
                        'findings': legacy_findings
                    },
                    'cve_analysis': cve_report,
                    'form_analysis': {
                        'total_forms': len(form_findings),
                        'forms': form_findings
                    },
                    'owasp_vulnerabilities': owasp_results,
                    'executive_summary': self._generate_executive_summary(
                        recon_results, legacy_findings, cve_report, form_findings, owasp_results
                    )
                }
                
                # Print summary
                self._print_scan_summary(comprehensive_results)
                
                return comprehensive_results
                
            finally:
                await session.close()
                
        except Exception as e:
            self.logger.error(f"❌ Error during hunt: {e}")
            raise
    
    def _generate_executive_summary(self, recon_results, legacy_findings, 
                                   cve_report, form_findings, owasp_results):
        """Generate executive summary of all findings"""
        
        # Count vulnerabilities by severity
        total_critical = 0
        total_high = 0
        total_medium = 0
        total_low = 0
        
        # CVE vulnerabilities
        total_critical += cve_report.get('severity_summary', {}).get('critical', 0)
        total_high += cve_report.get('severity_summary', {}).get('high', 0)
        total_medium += cve_report.get('severity_summary', {}).get('medium', 0)
        total_low += cve_report.get('severity_summary', {}).get('low', 0)
        
        # Legacy software issues
        for finding in legacy_findings:
            for issue in finding.get('issues', []):
                severity = issue.get('severity', 'low')
                if severity == 'critical':
                    total_critical += 1
                elif severity == 'high':
                    total_high += 1
                elif severity == 'medium':
                    total_medium += 1
                else:
                    total_low += 1
        
        # OWASP vulnerabilities
        for vuln in owasp_results.get('vulnerabilities', []):
            severity = vuln.get('severity', 'low')
            if severity == 'critical':
                total_critical += 1
            elif severity == 'high':
                total_high += 1
            elif severity == 'medium':
                total_medium += 1
            else:
                total_low += 1
        
        # Calculate overall risk score
        risk_score = min(100, (total_critical * 25) + (total_high * 15) + 
                        (total_medium * 10) + (total_low * 5))
        
        # Determine risk level
        if risk_score >= 80:
            risk_level = "CRITICAL"
        elif risk_score >= 60:
            risk_level = "HIGH"
        elif risk_score >= 40:
            risk_level = "MEDIUM"
        elif risk_score >= 20:
            risk_level = "LOW"
        else:
            risk_level = "MINIMAL"
        
        return {
            'risk_level': risk_level,
            'risk_score': risk_score,
            'total_vulnerabilities': total_critical + total_high + total_medium + total_low,
            'severity_breakdown': {
                'critical': total_critical,
                'high': total_high,
                'medium': total_medium,
                'low': total_low
            },
            'key_findings': {
                'subdomains_found': len(recon_results.get('subdomains', [])),
                'technologies_detected': len(recon_results.get('technologies', {})),
                'legacy_software': len(legacy_findings),
                'cves_found': cve_report.get('total_cves_found', 0),
                'forms_analyzed': len(form_findings),
                'owasp_vulnerabilities': len(owasp_results.get('vulnerabilities', []))
            },
            'recommendations': [
                "Immediately address all critical and high-severity vulnerabilities",
                "Update legacy software to supported versions",
                "Implement proper input validation for all forms",
                "Apply security patches for identified CVEs",
                "Regular security assessments and monitoring"
            ]
        }
    
    def _print_scan_summary(self, results):
        """Print scan summary to console"""
        
        summary = results['executive_summary']
        
        print("\n" + "="*60)
        print("🎯 ELITE WEB HUNTER - SCAN SUMMARY")
        print("="*60)
        print(f"Target: {results['scan_info']['target']}")
        print(f"Risk Level: {summary['risk_level']}")
        print(f"Risk Score: {summary['risk_score']}/100")
        print(f"Total Vulnerabilities: {summary['total_vulnerabilities']}")
        
        print("\n📊 Severity Breakdown:")
        print(f"  🔴 Critical: {summary['severity_breakdown']['critical']}")
        print(f"  🟠 High: {summary['severity_breakdown']['high']}")
        print(f"  🟡 Medium: {summary['severity_breakdown']['medium']}")
        print(f"  🟢 Low: {summary['severity_breakdown']['low']}")
        
        print("\n🔍 Discovery Summary:")
        findings = summary['key_findings']
        print(f"  Subdomains: {findings['subdomains_found']}")
        print(f"  Technologies: {findings['technologies_detected']}")
        print(f"  Legacy Software: {findings['legacy_software']}")
        print(f"  CVEs Found: {findings['cves_found']}")
        print(f"  Forms Analyzed: {findings['forms_analyzed']}")
        print(f"  OWASP Vulns: {findings['owasp_vulnerabilities']}")
        
        print("\n📁 Reports generated in: results/")
        print("="*60)
        
    async def run_dashboard(self, port=8080):
        """Run web dashboard"""
        self.logger.info(f"🌐 Starting Elite Web Hunter Dashboard on port {port}")
        # Dashboard implementation would go here
        print(f"Dashboard feature coming soon... Port {port}")
        
    async def run_api(self, port=8000):
        """Run API server"""  
        self.logger.info(f"🔌 Starting Elite Web Hunter API on port {port}")
        # API implementation would go here
        print(f"API feature coming soon... Port {port}")


async def main():
    """Main entry point"""
    
    parser = argparse.ArgumentParser(
        description="� Elite Web Hunter v2.0 - Advanced Security Testing Framework"
    )
    
    parser.add_argument(
        "target",
        help="Target domain (e.g., example.com)"
    )
    
    parser.add_argument(
        "-o", "--output",
        default="results",
        help="Output directory for reports (default: results)"
    )
    
    parser.add_argument(
        "--dashboard",
        action="store_true",
        help="Start web dashboard"
    )
    
    parser.add_argument(
        "--api",
        action="store_true", 
        help="Start API server"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Initialize Elite Web Hunter
    hunter = EliteWebHunter()
    
    try:
        if args.dashboard:
            await hunter.run_dashboard()
        elif args.api:
            await hunter.run_api()
        else:
            # Run main hunt
            results = await hunter.hunt(args.target, args.output)
            
    except KeyboardInterrupt:
        print("\n🛑 Scan interrupted by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
    main()
