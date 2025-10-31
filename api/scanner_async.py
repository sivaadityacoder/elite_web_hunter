"""
Enhanced Elite Web Hunter Fast Mode with proper async integration
"""

import asyncio
import aiohttp
import json
from datetime import datetime
from typing import Dict, Any, List
import sys
import os

# Add the parent directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.engine import WebSecurityEngine
from intelligence.enhanced_dorking import EnhancedDorker
from intelligence.professional_recon import ProfessionalRecon
from modules.cve_checker import CVEChecker
from modules.legacy_detector import LegacyDetector
from exploits.owasp_hunter import OWASPHunter
from reports.generator import ReportGenerator
from core.logger import get_logger

class AsyncFastSecurityScanner:
    """Async version of FastSecurityScanner for API integration"""
    
    def __init__(self):
        self.logger = get_logger()
        self.engine = WebSecurityEngine()
        self.dorker = EnhancedDorker()
        self.recon = ProfessionalRecon()
        self.cve_checker = CVEChecker()
        self.legacy_detector = LegacyDetector()
        self.owasp_hunter = OWASPHunter()
        self.report_generator = ReportGenerator()
        
    async def fast_assessment(self, target: str) -> Dict[str, Any]:
        """
        Perform fast security assessment suitable for API calls
        """
        self.logger.info(f"Starting fast assessment for {target}")
        
        results = {
            "target": target,
            "scan_type": "fast",
            "timestamp": datetime.now().isoformat(),
            "phases": {},
            "summary": {
                "total_vulnerabilities": 0,
                "critical_issues": 0,
                "warnings": 0,
                "scan_duration": 0
            }
        }
        
        start_time = datetime.now()
        
        try:
            # Phase 1: Quick Reconnaissance
            recon_data = await self._quick_recon(target)
            results["phases"]["reconnaissance"] = recon_data
            
            # Phase 2: Legacy Detection
            legacy_data = await self._legacy_detection(target)
            results["phases"]["legacy_detection"] = legacy_data
            
            # Phase 3: CVE Analysis
            cve_data = await self._cve_analysis(target, recon_data)
            results["phases"]["cve_analysis"] = cve_data
            
            # Phase 4: OWASP Testing
            owasp_data = await self._owasp_testing(target)
            results["phases"]["owasp_testing"] = owasp_data
            
            # Calculate summary
            end_time = datetime.now()
            results["summary"]["scan_duration"] = (end_time - start_time).total_seconds()
            
            # Count vulnerabilities
            vuln_count = 0
            critical_count = 0
            
            if isinstance(owasp_data, dict) and "vulnerabilities" in owasp_data:
                vuln_count = len(owasp_data["vulnerabilities"])
                critical_count = len([v for v in owasp_data["vulnerabilities"] 
                                    if v.get("severity") == "Critical"])
            
            results["summary"]["total_vulnerabilities"] = vuln_count
            results["summary"]["critical_issues"] = critical_count
            
            self.logger.info(f"Fast assessment completed: {vuln_count} vulnerabilities found")
            
        except Exception as e:
            self.logger.error(f"Error during fast assessment: {str(e)}")
            results["error"] = str(e)
            
        return results
    
    async def _quick_recon(self, target: str) -> Dict[str, Any]:
        """Quick reconnaissance phase"""
        try:
            # Basic domain analysis
            recon_data = await asyncio.to_thread(self.recon.basic_analysis, target)
            
            # Technology detection
            tech_data = await asyncio.to_thread(self.engine.detect_technologies, target)
            
            return {
                "domain_info": recon_data if recon_data else {},
                "technologies": tech_data if tech_data else {},
                "status": "completed"
            }
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    async def _legacy_detection(self, target: str) -> Dict[str, Any]:
        """Legacy system detection phase"""
        try:
            legacy_results = await asyncio.to_thread(self.legacy_detector.scan_target, target)
            
            # Ensure proper format
            if isinstance(legacy_results, dict):
                return {
                    "legacy_systems": legacy_results.get("findings", []),
                    "risk_level": legacy_results.get("risk_level", "Unknown"),
                    "status": "completed"
                }
            else:
                return {
                    "legacy_systems": [],
                    "risk_level": "Unknown",
                    "status": "completed"
                }
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    async def _cve_analysis(self, target: str, recon_data: Dict[str, Any]) -> Dict[str, Any]:
        """CVE analysis phase"""
        try:
            # Extract technologies for CVE checking
            technologies = []
            if "technologies" in recon_data:
                tech_data = recon_data["technologies"]
                if isinstance(tech_data, dict):
                    technologies = list(tech_data.keys())
            
            # Check CVEs
            cve_results = await asyncio.to_thread(self.cve_checker.check_target_cves, target)
            
            # Ensure proper format
            if isinstance(cve_results, dict):
                return {
                    "cves_found": cve_results.get("cves", []),
                    "severity_breakdown": cve_results.get("severity_breakdown", {}),
                    "status": "completed"
                }
            else:
                return {
                    "cves_found": [],
                    "severity_breakdown": {},
                    "status": "completed"
                }
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    async def _owasp_testing(self, target: str) -> Dict[str, Any]:
        """OWASP testing phase"""
        try:
            owasp_results = await asyncio.to_thread(self.owasp_hunter.comprehensive_scan, target)
            
            # Ensure proper format
            if isinstance(owasp_results, dict):
                return {
                    "vulnerabilities": owasp_results.get("vulnerabilities", []),
                    "owasp_categories": owasp_results.get("categories", {}),
                    "status": "completed"
                }
            else:
                return {
                    "vulnerabilities": [],
                    "owasp_categories": {},
                    "status": "completed"
                }
        except Exception as e:
            return {"error": str(e), "status": "failed"}

# For backward compatibility
class FastSecurityScanner(AsyncFastSecurityScanner):
    """Synchronous wrapper for the async scanner"""
    
    def fast_assessment(self, target: str) -> Dict[str, Any]:
        """Synchronous version of fast_assessment"""
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        return loop.run_until_complete(super().fast_assessment(target))

if __name__ == "__main__":
    # Interactive mode for testing
    target = input("\n🎯 Enter target domain: ").strip()
    
    if not target:
        print("❌ No target provided")
        sys.exit(1)
    
    print(f"\n🚀 Starting fast assessment of {target}")
    
    scanner = FastSecurityScanner()
    results = scanner.fast_assessment(target)
    
    print(f"\n✅ Assessment completed in {results['summary']['scan_duration']:.2f} seconds")
    print(f"🔍 Vulnerabilities found: {results['summary']['total_vulnerabilities']}")
    print(f"🚨 Critical issues: {results['summary']['critical_issues']}")
    
    # Generate report
    report_path = f"results/fast_scan_{target.replace('.', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    os.makedirs("results", exist_ok=True)
    
    with open(report_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"📄 Report saved to: {report_path}")