"""
🛡️ Enhanced CVE Integration Module
Real-time CVE checking with comprehensive database
"""

import asyncio
import aiohttp
import json
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import logging
from database.cve_database import CVE_DATABASE

class EnhancedCVEChecker:
    """Enhanced CVE checking with real-time integration"""
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session
        self.logger = logging.getLogger(__name__)
        self.cve_database = CVE_DATABASE
        self.nist_api_base = "https://services.nvd.nist.gov/rest/json/cves/2.0"
        
    async def check_cves_for_technology(self, technology: str, version: str = None) -> List[Dict[str, Any]]:
        """Check CVEs for specific technology and version"""
        
        cves = []
        
        # Check local database first
        local_cves = self._check_local_cve_database(technology, version)
        cves.extend(local_cves)
        
        # Enhance with NIST data if available
        try:
            nist_cves = await self._query_nist_api(technology, version)
            cves.extend(nist_cves)
        except Exception as e:
            self.logger.debug(f"NIST API query failed: {e}")
        
        # Remove duplicates and sort by CVSS score
        unique_cves = self._deduplicate_cves(cves)
        return sorted(unique_cves, key=lambda x: x.get('cvss_score', 0), reverse=True)
    
    def _check_local_cve_database(self, technology: str, version: str = None) -> List[Dict[str, Any]]:
        """Check local CVE database for matching vulnerabilities"""
        
        matching_cves = []
        tech_lower = technology.lower()
        
        # Search through CVE database
        for cve_id, cve_data in self.cve_database.items():
            # Check if technology matches
            affected_products = [p.lower() for p in cve_data.get('affected_products', [])]
            
            if any(tech_lower in product for product in affected_products):
                cve_info = {
                    'cve_id': cve_id,
                    'description': cve_data.get('description', ''),
                    'cvss_score': cve_data.get('cvss_score', 0.0),
                    'severity': cve_data.get('severity', 'unknown'),
                    'published_date': cve_data.get('published_date', ''),
                    'affected_products': cve_data.get('affected_products', []),
                    'affected_versions': cve_data.get('affected_versions', []),
                    'cwe_id': cve_data.get('cwe_id', ''),
                    'attack_vector': cve_data.get('attack_vector', ''),
                    'references': cve_data.get('references', []),
                    'exploit_available': cve_data.get('exploit_available', False),
                    'source': 'local_database'
                }
                
                # Version-specific filtering
                if version and cve_data.get('affected_versions'):
                    if self._version_is_affected(version, cve_data['affected_versions']):
                        matching_cves.append(cve_info)
                else:
                    matching_cves.append(cve_info)
        
        return matching_cves
    
    def _version_is_affected(self, version: str, affected_versions: List[str]) -> bool:
        """Check if specific version is affected by CVE"""
        
        for affected_version in affected_versions:
            # Handle version ranges (e.g., "< 4.9.19", ">= 5.0, < 5.8.3")
            if self._version_matches_criteria(version, affected_version):
                return True
        
        return False
    
    def _version_matches_criteria(self, version: str, criteria: str) -> bool:
        """Check if version matches vulnerability criteria"""
        
        try:
            # Simple version comparison logic
            # In production, use a proper version comparison library
            
            if criteria.startswith('<'):
                max_version = criteria.lstrip('< =').strip()
                return self._compare_versions(version, max_version) < 0
            
            elif criteria.startswith('<='):
                max_version = criteria.lstrip('<= ').strip()
                return self._compare_versions(version, max_version) <= 0
            
            elif criteria.startswith('>='):
                min_version = criteria.lstrip('>= ').strip()
                return self._compare_versions(version, min_version) >= 0
            
            elif criteria.startswith('>'):
                min_version = criteria.lstrip('> ').strip()
                return self._compare_versions(version, min_version) > 0
            
            elif criteria.startswith('='):
                exact_version = criteria.lstrip('= ').strip()
                return version == exact_version
            
            else:
                # Default to exact match
                return version == criteria
                
        except Exception:
            return False
    
    def _compare_versions(self, version1: str, version2: str) -> int:
        """Compare two version strings"""
        
        try:
            v1_parts = [int(x) for x in version1.split('.')]
            v2_parts = [int(x) for x in version2.split('.')]
            
            # Pad shorter version with zeros
            max_len = max(len(v1_parts), len(v2_parts))
            v1_parts.extend([0] * (max_len - len(v1_parts)))
            v2_parts.extend([0] * (max_len - len(v2_parts)))
            
            for i in range(max_len):
                if v1_parts[i] < v2_parts[i]:
                    return -1
                elif v1_parts[i] > v2_parts[i]:
                    return 1
            
            return 0
            
        except (ValueError, AttributeError):
            # Fallback to string comparison
            if version1 < version2:
                return -1
            elif version1 > version2:
                return 1
            else:
                return 0
    
    async def _query_nist_api(self, technology: str, version: str = None) -> List[Dict[str, Any]]:
        """Query NIST NVD API for additional CVE data"""
        
        cves = []
        
        try:
            # Build search parameters
            params = {
                'keywordSearch': technology,
                'resultsPerPage': 20,
                'startIndex': 0
            }
            
            # Add version-specific search if provided
            if version:
                params['keywordSearch'] = f"{technology} {version}"
            
            # Query NIST API
            async with self.session.get(
                self.nist_api_base,
                params=params,
                timeout=15,
                headers={'User-Agent': 'Elite-Web-Hunter/2.0'}
            ) as response:
                
                if response.status == 200:
                    data = await response.json()
                    vulnerabilities = data.get('vulnerabilities', [])
                    
                    for vuln in vulnerabilities:
                        cve_data = vuln.get('cve', {})
                        cve_id = cve_data.get('id', '')
                        
                        # Extract CVSS score
                        cvss_score = 0.0
                        metrics = cve_data.get('metrics', {})
                        
                        if 'cvssMetricV31' in metrics:
                            cvss_score = metrics['cvssMetricV31'][0]['cvssData'].get('baseScore', 0.0)
                        elif 'cvssMetricV30' in metrics:
                            cvss_score = metrics['cvssMetricV30'][0]['cvssData'].get('baseScore', 0.0)
                        elif 'cvssMetricV2' in metrics:
                            cvss_score = metrics['cvssMetricV2'][0]['cvssData'].get('baseScore', 0.0)
                        
                        # Extract description
                        descriptions = cve_data.get('descriptions', [])
                        description = ''
                        for desc in descriptions:
                            if desc.get('lang') == 'en':
                                description = desc.get('value', '')
                                break
                        
                        # Extract references
                        references = []
                        refs = cve_data.get('references', [])
                        for ref in refs[:3]:  # Limit to 3 references
                            references.append(ref.get('url', ''))
                        
                        cve_info = {
                            'cve_id': cve_id,
                            'description': description,
                            'cvss_score': cvss_score,
                            'severity': self._cvss_to_severity(cvss_score),
                            'published_date': cve_data.get('published', ''),
                            'last_modified': cve_data.get('lastModified', ''),
                            'references': references,
                            'source': 'nist_nvd'
                        }
                        
                        cves.append(cve_info)
                
        except Exception as e:
            self.logger.debug(f"NIST API query error: {e}")
        
        return cves
    
    def _cvss_to_severity(self, cvss_score: float) -> str:
        """Convert CVSS score to severity level"""
        
        if cvss_score >= 9.0:
            return 'critical'
        elif cvss_score >= 7.0:
            return 'high'
        elif cvss_score >= 4.0:
            return 'medium'
        elif cvss_score > 0.0:
            return 'low'
        else:
            return 'informational'
    
    def _deduplicate_cves(self, cves: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate CVEs and merge information"""
        
        seen_cves = {}
        
        for cve in cves:
            cve_id = cve.get('cve_id', '')
            
            if cve_id in seen_cves:
                # Merge information from multiple sources
                existing = seen_cves[cve_id]
                
                # Prefer local database information when available
                if cve.get('source') == 'local_database':
                    seen_cves[cve_id] = cve
                elif existing.get('source') != 'local_database':
                    # Merge NIST data
                    if not existing.get('cvss_score') and cve.get('cvss_score'):
                        existing['cvss_score'] = cve['cvss_score']
                        existing['severity'] = cve['severity']
                    
                    # Merge references
                    existing_refs = set(existing.get('references', []))
                    new_refs = set(cve.get('references', []))
                    existing['references'] = list(existing_refs.union(new_refs))
            else:
                seen_cves[cve_id] = cve
        
        return list(seen_cves.values())
    
    async def get_technology_risk_assessment(self, technologies: Dict[str, str]) -> Dict[str, Any]:
        """Get comprehensive risk assessment for detected technologies"""
        
        risk_assessment = {
            'overall_risk_score': 0,
            'critical_cves': 0,
            'high_cves': 0,
            'medium_cves': 0,
            'low_cves': 0,
            'total_cves': 0,
            'technology_risks': {},
            'top_vulnerabilities': [],
            'recommendations': []
        }
        
        all_cves = []
        
        for tech_name, version in technologies.items():
            tech_cves = await self.check_cves_for_technology(tech_name, version)
            
            # Calculate technology-specific risk
            tech_risk = self._calculate_technology_risk(tech_cves)
            
            risk_assessment['technology_risks'][tech_name] = {
                'version': version,
                'cve_count': len(tech_cves),
                'risk_score': tech_risk['risk_score'],
                'severity_breakdown': tech_risk['severity_breakdown'],
                'top_cves': tech_cves[:5]  # Top 5 most critical
            }
            
            all_cves.extend(tech_cves)
        
        # Overall risk calculation
        risk_assessment['total_cves'] = len(all_cves)
        
        # Count by severity
        for cve in all_cves:
            severity = cve.get('severity', 'unknown')
            if severity == 'critical':
                risk_assessment['critical_cves'] += 1
            elif severity == 'high':
                risk_assessment['high_cves'] += 1
            elif severity == 'medium':
                risk_assessment['medium_cves'] += 1
            elif severity == 'low':
                risk_assessment['low_cves'] += 1
        
        # Calculate overall risk score
        risk_assessment['overall_risk_score'] = (
            risk_assessment['critical_cves'] * 25 +
            risk_assessment['high_cves'] * 15 +
            risk_assessment['medium_cves'] * 10 +
            risk_assessment['low_cves'] * 5
        )
        
        # Top vulnerabilities (highest CVSS scores)
        risk_assessment['top_vulnerabilities'] = sorted(
            all_cves, key=lambda x: x.get('cvss_score', 0), reverse=True
        )[:10]
        
        # Generate recommendations
        risk_assessment['recommendations'] = self._generate_cve_recommendations(
            risk_assessment, technologies
        )
        
        return risk_assessment
    
    def _calculate_technology_risk(self, cves: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate risk score for a specific technology"""
        
        severity_breakdown = {
            'critical': 0,
            'high': 0,
            'medium': 0,
            'low': 0
        }
        
        for cve in cves:
            severity = cve.get('severity', 'unknown')
            if severity in severity_breakdown:
                severity_breakdown[severity] += 1
        
        # Calculate risk score
        risk_score = (
            severity_breakdown['critical'] * 25 +
            severity_breakdown['high'] * 15 +
            severity_breakdown['medium'] * 10 +
            severity_breakdown['low'] * 5
        )
        
        return {
            'risk_score': min(risk_score, 100),  # Cap at 100
            'severity_breakdown': severity_breakdown
        }
    
    def _generate_cve_recommendations(self, risk_assessment: Dict[str, Any], 
                                     technologies: Dict[str, str]) -> List[str]:
        """Generate CVE-based security recommendations"""
        
        recommendations = []
        
        # High-level recommendations based on risk
        if risk_assessment['critical_cves'] > 0:
            recommendations.append(
                f"URGENT: {risk_assessment['critical_cves']} critical vulnerabilities found - immediate patching required"
            )
        
        if risk_assessment['high_cves'] > 5:
            recommendations.append(
                f"High priority: {risk_assessment['high_cves']} high-severity vulnerabilities need attention"
            )
        
        # Technology-specific recommendations
        for tech_name, tech_data in risk_assessment['technology_risks'].items():
            if tech_data['risk_score'] > 50:
                recommendations.append(
                    f"Update {tech_name} {tech_data['version']} - {tech_data['cve_count']} vulnerabilities found"
                )
        
        # General security recommendations
        recommendations.extend([
            "Implement automated vulnerability scanning",
            "Subscribe to security advisories for your technology stack",
            "Establish a patch management process",
            "Consider using Web Application Firewalls (WAF) as temporary mitigation",
            "Regularly review and update third-party components"
        ])
        
        return recommendations
    
    async def generate_cve_report(self, hostname: str, technologies: Dict[str, str]) -> Dict[str, Any]:
        """Generate comprehensive CVE report"""
        
        risk_assessment = await self.get_technology_risk_assessment(technologies)
        
        return {
            'hostname': hostname,
            'scan_date': datetime.now().isoformat(),
            'technologies_scanned': len(technologies),
            'total_cves_found': risk_assessment['total_cves'],
            'overall_risk_score': risk_assessment['overall_risk_score'],
            'risk_level': self._get_risk_level(risk_assessment['overall_risk_score']),
            'severity_summary': {
                'critical': risk_assessment['critical_cves'],
                'high': risk_assessment['high_cves'],
                'medium': risk_assessment['medium_cves'],
                'low': risk_assessment['low_cves']
            },
            'technology_breakdown': risk_assessment['technology_risks'],
            'top_vulnerabilities': risk_assessment['top_vulnerabilities'][:5],
            'recommendations': risk_assessment['recommendations'],
            'executive_summary': self._generate_executive_summary(risk_assessment, technologies)
        }
    
    def _get_risk_level(self, risk_score: int) -> str:
        """Convert risk score to risk level"""
        
        if risk_score >= 80:
            return 'CRITICAL'
        elif risk_score >= 60:
            return 'HIGH'
        elif risk_score >= 40:
            return 'MEDIUM'
        elif risk_score >= 20:
            return 'LOW'
        else:
            return 'MINIMAL'
    
    def _generate_executive_summary(self, risk_assessment: Dict[str, Any], 
                                   technologies: Dict[str, str]) -> str:
        """Generate executive summary for CVE report"""
        
        summary_parts = []
        
        total_cves = risk_assessment['total_cves']
        critical_cves = risk_assessment['critical_cves']
        high_cves = risk_assessment['high_cves']
        
        if total_cves == 0:
            return "No known vulnerabilities found in the detected technology stack."
        
        if critical_cves > 0:
            summary_parts.append(
                f"CRITICAL: {critical_cves} critical vulnerabilities require immediate attention"
            )
        
        if high_cves > 0:
            summary_parts.append(
                f"{high_cves} high-severity vulnerabilities identified"
            )
        
        # Most vulnerable technology
        most_vulnerable = max(
            risk_assessment['technology_risks'].items(),
            key=lambda x: x[1]['risk_score'],
            default=(None, {'risk_score': 0})
        )
        
        if most_vulnerable[0] and most_vulnerable[1]['risk_score'] > 0:
            summary_parts.append(
                f"{most_vulnerable[0]} poses the highest risk with {most_vulnerable[1]['cve_count']} vulnerabilities"
            )
        
        summary_parts.append(f"Total of {total_cves} vulnerabilities across {len(technologies)} technologies")
        
        return ". ".join(summary_parts) + "."
