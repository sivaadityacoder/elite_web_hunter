#!/usr/bin/env python3
"""
⚡ Elite Web Hunter v3.0 - FAST MODE
Quick Security Assessment (< 5 minutes)
"""

import asyncio
import aiohttp
import sys
import time
from datetime import datetime
import logging

# Core imports
from core.banner import display_banner
from core.logger import security_logger
from core.config import Config

# Fast mode modules (skipping heavy operations)
from intelligence.professional_recon import ProfessionalReconEngine
from modules.cve_checker import EnhancedCVEChecker
from modules.legacy_detector import LegacySoftwareDetector
from exploits.owasp_hunter import OWASPHunter
from reports.generator import ReportGenerator
from modules.legacy_detector import LegacySoftwareDetector
from exploits.owasp_hunter import OWASPHunter
from reports.generator import ReportGenerator

class EliteWebHunterFast:
    """Elite Web Hunter - Fast Mode (< 5 minutes)"""
    
    def __init__(self):
        self.config = Config()
        self.logger = logging.getLogger(__name__)
        self.start_time = datetime.now()
        
    async def fast_assessment(self, target_domain: str) -> dict:
        """Fast security assessment - skips heavy operations"""
        
        display_banner()
        
        print("🚀 FAST MODE ENABLED - Quick Assessment (< 5 minutes)")
        print("⚡ Skipping: Google Dorking, Extensive Automation, Bypass Techniques")
        print("=" * 80)
        
        self.logger.info(f"Starting FAST security assessment for: {target_domain}")
        
        assessment_results = {
            'target': target_domain,
            'mode': 'FAST',
            'scan_id': f"EWH_FAST_{int(time.time())}",
            'start_time': self.start_time.isoformat(),
            'phases': {}
        }
        
        # Initialize single session for all operations
        async with aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=15),  # Shorter timeout
            headers={'User-Agent': 'Elite Web Hunter v3.0 Fast Mode'}
        ) as session:
            try:
                # Phase 1: Quick Reconnaissance (Skip Google Dorking)
                self.logger.info("⚡ Phase 1: Quick Reconnaissance")
                recon_engine = ProfessionalReconEngine()
                recon_results = await recon_engine.comprehensive_reconnaissance(target_domain)
                assessment_results['phases']['reconnaissance'] = recon_results
                
                # Phase 2: Legacy Software Detection (Essential)
                self.logger.info("⚡ Phase 2: Legacy Software Detection")
                legacy_detector = LegacySoftwareDetector(session)
                legacy_results = await legacy_detector.detect_legacy_software(target_domain)
                assessment_results['phases']['legacy_detection'] = legacy_results
                
                # Phase 3: Quick CVE Check (Top 20 CVEs only)
                self.logger.info("⚡ Phase 3: Quick CVE Analysis")
                cve_checker = EnhancedCVEChecker(session)
                technologies = recon_results.get('technologies', {})
                cve_results = await cve_checker.get_technology_risk_assessment(technologies)
                assessment_results['phases']['cve_analysis'] = cve_results
                
                # Phase 4: Fast OWASP Testing (Essential tests only)
                self.logger.info("⚡ Phase 4: Fast OWASP Testing")
                owasp_hunter = OWASPHunter()
                owasp_hunter.session = session
                
                live_hosts = [{'hostname': target_domain, 'url': f'http://{target_domain}'}]
                owasp_vulnerabilities = await self._fast_owasp_scan(owasp_hunter, live_hosts)
                
                owasp_results = {
                    'vulnerabilities': owasp_vulnerabilities,
                    'total_tests': 5,  # Reduced test count
                    'hosts_tested': len(live_hosts),
                    'mode': 'fast'
                }
                assessment_results['phases']['owasp_testing'] = owasp_results
                
                # Phase 5: Fast Report Generation
                self.logger.info("⚡ Phase 5: Generating Fast Report")
                end_time = datetime.now()
                
                report_generator = ReportGenerator()
                # Pass vulnerabilities as list for report generation
                mock_vulnerabilities = owasp_vulnerabilities
                mock_exploits = {}
                mock_live_hosts = [{'hostname': target_domain}]
                mock_subdomains = [target_domain]
                output_dir = f"results_{target_domain.replace('.', '_')}"
                
                intelligence = assessment_results.get('phases', {}).get('reconnaissance', {})
                
                try:
                    report_paths = await report_generator.generate_report(
                        target_domain, 
                        intelligence,
                        mock_subdomains,
                        mock_live_hosts,
                        mock_vulnerabilities,
                        mock_exploits,
                        output_dir
                    )
                    assessment_results['reports'] = report_paths
                except Exception as report_error:
                    self.logger.error(f"Report generation error: {report_error}")
                    self.logger.error(f"Intelligence type: {type(intelligence)}")
                    self.logger.error(f"Intelligence value: {intelligence}")
                    raise
                
                # Calculate risk score
                risk_assessment = self._calculate_fast_risk_score(assessment_results)
                assessment_results['risk_assessment'] = risk_assessment
                assessment_results['end_time'] = end_time.isoformat()
                assessment_results['duration'] = str(end_time - self.start_time)
                
                self._display_fast_results(assessment_results)
                
                return assessment_results
                
            except Exception as e:
                import traceback
                self.logger.error(f"Error during fast assessment: {e}")
                self.logger.error(f"Traceback: {traceback.format_exc()}")
                raise
    
    async def _fast_owasp_scan(self, owasp_hunter, live_hosts):
        """Fast OWASP scan - essential tests only"""
        
        vulnerabilities = []
        
        for host in live_hosts:
            hostname = host.get('hostname')
            
            try:
                # Only run critical tests
                fast_methods = [
                    owasp_hunter._test_xss_vulnerabilities(hostname),
                    owasp_hunter._test_injection_vulnerabilities(hostname),
                    owasp_hunter._test_broken_authentication(hostname),
                ]
                
                results = await asyncio.gather(*fast_methods, return_exceptions=True)
                
                for result in results:
                    if isinstance(result, list):
                        vulnerabilities.extend(result)
                    elif isinstance(result, Exception):
                        self.logger.debug(f"Fast scan method failed: {result}")
                        
            except Exception as e:
                self.logger.debug(f"Fast OWASP scan error for {hostname}: {e}")
                continue
                
        return vulnerabilities
    
    def _calculate_fast_risk_score(self, results: dict) -> dict:
        """Calculate risk score for fast mode"""
        
        risk_score = 0
        findings = []
        
        phases = results.get('phases', {})
        
        # Legacy software risks
        if 'legacy_detection' in phases:
            legacy_data = phases['legacy_detection']
            # Legacy detector returns a list of findings
            eol_software = len([finding for finding in legacy_data if isinstance(finding, dict) and finding.get('is_eol', False)])
            risk_score += eol_software * 15
            
            if eol_software > 0:
                findings.append(f"{eol_software} end-of-life software component(s)")
        
        # CVE risks
        if 'cve_analysis' in phases:
            cve_data = phases['cve_analysis']
            critical_cves = cve_data.get('critical_cves', 0)
            high_cves = cve_data.get('high_cves', 0)
            
            risk_score += critical_cves * 30
            risk_score += high_cves * 20
            
            if critical_cves > 0:
                findings.append(f"{critical_cves} critical CVE(s)")
            if high_cves > 0:
                findings.append(f"{high_cves} high CVE(s)")
        
        # OWASP risks
        if 'owasp_testing' in phases:
            owasp_data = phases['owasp_testing']
            owasp_vulns = len(owasp_data.get('vulnerabilities', []))
            risk_score += owasp_vulns * 15
            
            if owasp_vulns > 0:
                findings.append(f"{owasp_vulns} OWASP vulnerability(ies)")
        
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
            'overall_risk_level': risk_level,
            'risk_score': min(risk_score, 100),
            'key_findings': findings,
            'total_findings': len(findings)
        }
    
    def _display_fast_results(self, results: dict):
        """Display fast mode results"""
        
        print("\n" + "=" * 80)
        print("🎯 ELITE WEB HUNTER v3.0 - FAST MODE RESULTS")
        print("=" * 80)
        
        target = results.get('target')
        duration = results.get('duration', 'Unknown')
        risk_assessment = results.get('risk_assessment', {})
        
        print(f"🎯 Target: {target}")
        print(f"⏱️  Duration: {duration}")
        print(f"🚨 Risk Level: {risk_assessment.get('overall_risk_level', 'Unknown')}")
        print(f"📊 Risk Score: {risk_assessment.get('risk_score', 0)}/100")
        
        # Display key findings
        findings = risk_assessment.get('key_findings', [])
        if findings:
            print(f"\n🔍 Key Findings ({len(findings)}):")
            for i, finding in enumerate(findings, 1):
                print(f"  {i}. {finding}")
        else:
            print("\n✅ No major security issues detected in fast scan")
        
        # Display OWASP results
        owasp_data = results.get('phases', {}).get('owasp_testing', {})
        vulns = owasp_data.get('vulnerabilities', [])
        if vulns:
            print(f"\n⚡ OWASP Vulnerabilities Found: {len(vulns)}")
            for vuln in vulns[:5]:  # Show first 5
                print(f"   • {vuln.get('type', 'Unknown').replace('_', ' ').title()} - {vuln.get('severity', 'unknown').title()}")
        
        # Display reports
        reports = results.get('reports', {})
        if reports:
            print(f"\n📄 Reports Generated:")
            for report_type, path in reports.get('reports', {}).items():
                print(f"   • {report_type.upper()}: {path}")
        
        print("\n" + "=" * 80)
        print("✅ FAST MODE ASSESSMENT COMPLETED")
        print("💡 For comprehensive assessment, run normal mode (takes ~20+ minutes)")
        print("=" * 80)

async def main():
    """Main function for fast mode"""
    
    if len(sys.argv) != 2:
        print("Usage: python3 elite_hunter_fast.py <target_domain>")
        print("Example: python3 elite_hunter_fast.py example.com")
        sys.exit(1)
    
    target_domain = sys.argv[1]
    
    # Initialize fast hunter
    fast_hunter = EliteWebHunterFast()
    
    try:
        start_time = time.time()
        await fast_hunter.fast_assessment(target_domain)
        end_time = time.time()
        
        print(f"\n⚡ Total execution time: {end_time - start_time:.2f} seconds")
        
    except KeyboardInterrupt:
        print("\n❌ Assessment interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Assessment failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())