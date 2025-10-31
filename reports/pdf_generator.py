"""
📄 PDF Report Generator with Advanced Dorking Results
Professional PDF reports with comprehensive OSINT findings
"""

import os
import json
from datetime import datetime
from typing import Dict, List, Any, Optional
import logging
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, black, red, orange, green, blue
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.platypus import Image as RLImage
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from io import BytesIO
import base64

class PDFReportGenerator:
    """Advanced PDF Report Generator for Elite Web Hunter"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom styles for PDF generation"""
        
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Title'],
            fontSize=24,
            textColor=HexColor('#2E86AB'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Subtitle style
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading1'],
            fontSize=18,
            textColor=HexColor('#A23B72'),
            spaceAfter=20,
            spaceBefore=20,
            fontName='Helvetica-Bold'
        ))
        
        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=HexColor('#F18F01'),
            spaceAfter=12,
            spaceBefore=15,
            fontName='Helvetica-Bold'
        ))
        
        # Critical finding style
        self.styles.add(ParagraphStyle(
            name='CriticalFinding',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#DC2626'),
            leftIndent=20,
            fontName='Helvetica-Bold'
        ))
        
        # High finding style
        self.styles.add(ParagraphStyle(
            name='HighFinding',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#EA580C'),
            leftIndent=20,
            fontName='Helvetica'
        ))
        
        # Medium finding style
        self.styles.add(ParagraphStyle(
            name='MediumFinding',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=HexColor('#D97706'),
            leftIndent=20,
            fontName='Helvetica'
        ))
        
        # Code style
        self.styles.add(ParagraphStyle(
            name='CodeStyle',
            parent=self.styles['Normal'],
            fontSize=9,
            fontName='Courier',
            backgroundColor=HexColor('#F3F4F6'),
            leftIndent=20,
            rightIndent=20,
            spaceAfter=10
        ))
        
        # Executive summary style
        self.styles.add(ParagraphStyle(
            name='ExecutiveSummary',
            parent=self.styles['Normal'],
            fontSize=12,
            textColor=HexColor('#374151'),
            alignment=TA_JUSTIFY,
            spaceAfter=15
        ))
    
    async def generate_comprehensive_pdf_report(self, target_domain: str, 
                                              intelligence: Dict,
                                              dorking_results: Dict,
                                              vulnerabilities: List[Dict],
                                              advanced_findings: List[Dict],
                                              output_dir: str) -> str:
        """Generate comprehensive PDF report with all findings"""
        
        self.logger.info("📄 Generating comprehensive PDF report...")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pdf_filename = f"elite_security_report_{target_domain.replace('.', '_')}_{timestamp}_sivaaditya.pdf"
        pdf_path = os.path.join(output_dir, pdf_filename)
        
        # Create PDF document
        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50
        )
        
        # Build content
        story = []
        
        # Title page
        story.extend(self._create_title_page(target_domain, timestamp))
        story.append(PageBreak())
        
        # Executive summary
        story.extend(self._create_executive_summary(target_domain, intelligence, 
                                                  vulnerabilities, advanced_findings))
        story.append(PageBreak())
        
        # Table of contents
        story.extend(self._create_table_of_contents())
        story.append(PageBreak())
        
        # OSINT Intelligence section
        story.extend(self._create_intelligence_section(intelligence))
        story.append(PageBreak())
        
        # Google Dorking results
        story.extend(self._create_dorking_section(dorking_results))
        story.append(PageBreak())
        
        # Vulnerability findings
        story.extend(self._create_vulnerability_section(vulnerabilities))
        story.append(PageBreak())
        
        # Advanced testing results
        story.extend(self._create_advanced_testing_section(advanced_findings))
        story.append(PageBreak())
        
        # Risk assessment
        story.extend(self._create_risk_assessment_section(vulnerabilities, advanced_findings))
        story.append(PageBreak())
        
        # Recommendations
        story.extend(self._create_recommendations_section(vulnerabilities, advanced_findings))
        story.append(PageBreak())
        
        # Technical appendix
        story.extend(self._create_technical_appendix(target_domain))
        
        # Add signature section
        story.append(PageBreak())
        story.extend(self._create_signature_section())
        
        # Build PDF
        doc.build(story)
        
        self.logger.info(f"✅ PDF report generated: {pdf_path}")
        return pdf_path
    
    def _create_title_page(self, target_domain: str, timestamp: str) -> List:
        """Create professional title page"""
        
        content = []
        
        # Add some space from top
        content.append(Spacer(1, 100))
        
        # Main title
        title = Paragraph(
            "🚀 ELITE WEB HUNTER<br/>COMPREHENSIVE SECURITY ASSESSMENT",
            self.styles['CustomTitle']
        )
        content.append(title)
        content.append(Spacer(1, 50))
        
        # Target information
        target_info = f"""
        <para alignment="center" fontSize="16" textColor="#4B5563">
            <b>Target:</b> {target_domain}<br/>
            <b>Assessment Date:</b> {timestamp[:8]}<br/>
            <b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </para>
        """
        content.append(Paragraph(target_info, self.styles['Normal']))
        content.append(Spacer(1, 80))
        
        # Security classification
        classification = """
        <para alignment="center" fontSize="12" textColor="#DC2626">
            <b>CONFIDENTIAL - SECURITY ASSESSMENT REPORT</b><br/>
            This document contains sensitive security information and should be handled accordingly.
        </para>
        """
        content.append(Paragraph(classification, self.styles['Normal']))
        content.append(Spacer(1, 100))
        
        # Scanner information
        scanner_info = """
        <para alignment="center" fontSize="14" textColor="#059669">
            <b>Generated by Elite Web Hunter v3.0</b><br/>
            AI-Enhanced Professional Security Testing Framework<br/>
            Advanced OSINT & Vulnerability Assessment Platform
        </para>
        """
        content.append(Paragraph(scanner_info, self.styles['Normal']))
        
        return content
    
    def _create_executive_summary(self, target_domain: str, intelligence: Dict,
                                vulnerabilities: List[Dict], advanced_findings: List[Dict]) -> List:
        """Create executive summary section"""
        
        content = []
        
        # Section header
        content.append(Paragraph("EXECUTIVE SUMMARY", self.styles['CustomSubtitle']))
        
        # Overview
        total_vulns = len(vulnerabilities) + len(advanced_findings)
        critical_vulns = len([v for v in vulnerabilities + advanced_findings 
                            if v.get('severity') == 'critical'])
        high_vulns = len([v for v in vulnerabilities + advanced_findings 
                        if v.get('severity') == 'high'])
        
        overview = f"""
        Elite Web Hunter conducted a comprehensive security assessment of <b>{target_domain}</b> 
        and its associated digital infrastructure. The assessment utilized advanced OSINT techniques, 
        Google Dorking, and state-of-the-art vulnerability testing methodologies to identify 
        security weaknesses and potential attack vectors.
        
        <br/><br/>
        
        <b>Key Findings:</b>
        <br/>• Total Security Issues Identified: <font color="red"><b>{total_vulns}</b></font>
        <br/>• Critical Vulnerabilities: <font color="red"><b>{critical_vulns}</b></font>
        <br/>• High-Severity Issues: <font color="orange"><b>{high_vulns}</b></font>
        <br/>• Intelligence Sources Analyzed: <font color="blue"><b>{len(intelligence.get('sources', []))}</b></font>
        <br/>• Google Dorks Executed: <font color="blue"><b>{intelligence.get('dorking_queries', 0)}</b></font>
        """
        
        content.append(Paragraph(overview, self.styles['ExecutiveSummary']))
        content.append(Spacer(1, 20))
        
        # Risk level assessment
        risk_level = self._calculate_overall_risk(vulnerabilities + advanced_findings)
        risk_color = self._get_risk_color(risk_level)
        
        risk_summary = f"""
        <para alignment="center" fontSize="16" textColor="{risk_color}">
            <b>OVERALL RISK LEVEL: {risk_level}</b>
        </para>
        """
        content.append(Paragraph(risk_summary, self.styles['Normal']))
        content.append(Spacer(1, 20))
        
        # Executive recommendations
        exec_recommendations = """
        <b>Executive Recommendations:</b>
        <br/>1. Immediate remediation of critical and high-severity vulnerabilities
        <br/>2. Implementation of comprehensive Web Application Firewall (WAF)
        <br/>3. Enhanced security monitoring and incident response capabilities
        <br/>4. Regular security assessments and penetration testing
        <br/>5. Security awareness training for development and operations teams
        """
        
        content.append(Paragraph(exec_recommendations, self.styles['ExecutiveSummary']))
        
        return content
    
    def _create_table_of_contents(self) -> List:
        """Create table of contents"""
        
        content = []
        
        content.append(Paragraph("TABLE OF CONTENTS", self.styles['CustomSubtitle']))
        
        toc_data = [
            ["Section", "Page"],
            ["1. Executive Summary", "3"],
            ["2. OSINT Intelligence Gathering", "4"],
            ["3. Google Dorking Results", "5"],
            ["4. Vulnerability Assessment", "6"],
            ["5. Advanced Security Testing", "7"],
            ["6. Risk Assessment", "8"],
            ["7. Recommendations", "9"],
            ["8. Technical Appendix", "10"]
        ]
        
        toc_table = Table(toc_data, colWidths=[4*inch, 1*inch])
        toc_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), HexColor('#E5E7EB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), HexColor('#F9FAFB')),
            ('GRID', (0, 0), (-1, -1), 1, HexColor('#D1D5DB'))
        ]))
        
        content.append(toc_table)
        
        return content
    
    def _create_intelligence_section(self, intelligence: Dict) -> List:
        """Create OSINT intelligence section"""
        
        content = []
        
        content.append(Paragraph("OSINT INTELLIGENCE GATHERING", self.styles['CustomSubtitle']))
        
        # Intelligence overview
        intel_overview = """
        This section presents the results of comprehensive Open Source Intelligence (OSINT) 
        gathering conducted against the target domain. Multiple intelligence sources were 
        queried to build a complete picture of the target's digital footprint.
        """
        content.append(Paragraph(intel_overview, self.styles['Normal']))
        content.append(Spacer(1, 15))
        
        # Domain information
        if intelligence.get('domain_info'):
            content.append(Paragraph("Domain Information", self.styles['SectionHeader']))
            
            domain_data = [
                ["Property", "Value"],
                ["Domain", intelligence['domain_info'].get('domain', 'N/A')],
                ["Registrar", intelligence['domain_info'].get('registrar', 'N/A')],
                ["Creation Date", intelligence['domain_info'].get('creation_date', 'N/A')],
                ["Expiration Date", intelligence['domain_info'].get('expiration_date', 'N/A')],
                ["Name Servers", ', '.join(intelligence['domain_info'].get('name_servers', []))]
            ]
            
            domain_table = Table(domain_data, colWidths=[2*inch, 3*inch])
            domain_table.setStyle(self._get_table_style())
            content.append(domain_table)
            content.append(Spacer(1, 15))
        
        # Subdomain enumeration
        if intelligence.get('subdomains'):
            content.append(Paragraph("Subdomain Enumeration", self.styles['SectionHeader']))
            
            subdomains_text = f"""
            Discovered {len(intelligence['subdomains'])} subdomains through various techniques 
            including DNS brute-force, certificate transparency logs, and search engine queries.
            
            <br/><br/>
            
            <b>Discovered Subdomains:</b><br/>
            """
            
            for subdomain in intelligence['subdomains'][:20]:  # Limit to first 20
                subdomains_text += f"• {subdomain}<br/>"
            
            if len(intelligence['subdomains']) > 20:
                subdomains_text += f"<br/>... and {len(intelligence['subdomains']) - 20} more"
            
            content.append(Paragraph(subdomains_text, self.styles['Normal']))
            content.append(Spacer(1, 15))
        
        # Technology stack
        if intelligence.get('technologies'):
            content.append(Paragraph("Technology Stack Detection", self.styles['SectionHeader']))
            
            tech_text = "<b>Detected Technologies:</b><br/>"
            for tech_category, technologies in intelligence['technologies'].items():
                tech_text += f"<br/><b>{tech_category.title()}:</b><br/>"
                for tech in technologies:
                    tech_text += f"• {tech}<br/>"
            
            content.append(Paragraph(tech_text, self.styles['Normal']))
            content.append(Spacer(1, 15))
        
        return content
    
    def _create_dorking_section(self, dorking_results: Dict) -> List:
        """Create Google Dorking results section"""
        
        content = []
        
        content.append(Paragraph("GOOGLE DORKING INTELLIGENCE", self.styles['CustomSubtitle']))
        
        dorking_overview = """
        Google Dorking (Google Hacking) techniques were employed to discover sensitive 
        information, exposed files, and potential attack vectors through search engine queries. 
        This passive reconnaissance method helps identify publicly accessible sensitive data.
        """
        content.append(Paragraph(dorking_overview, self.styles['Normal']))
        content.append(Spacer(1, 15))
        
        # Dorking categories
        if dorking_results.get('categories'):
            for category, results in dorking_results['categories'].items():
                content.append(Paragraph(f"{category.title()} Results", self.styles['SectionHeader']))
                
                if results.get('findings'):
                    # Create table for findings
                    findings_data = [["Query", "Results Found", "Risk Level"]]
                    
                    for finding in results['findings'][:10]:  # Limit to 10 per category
                        risk_level = finding.get('risk_level', 'Medium')
                        findings_data.append([
                            finding.get('query', '')[:50] + '...' if len(finding.get('query', '')) > 50 else finding.get('query', ''),
                            str(finding.get('result_count', 0)),
                            risk_level
                        ])
                    
                    findings_table = Table(findings_data, colWidths=[3*inch, 1*inch, 1*inch])
                    findings_table.setStyle(self._get_table_style())
                    content.append(findings_table)
                    content.append(Spacer(1, 10))
                
                # Add specific findings details
                if results.get('sensitive_files'):
                    sensitive_text = "<b>Sensitive Files Discovered:</b><br/>"
                    for file_info in results['sensitive_files'][:5]:
                        sensitive_text += f"• {file_info.get('url', 'N/A')} ({file_info.get('type', 'Unknown')})<br/>"
                    
                    content.append(Paragraph(sensitive_text, self.styles['Normal']))
                    content.append(Spacer(1, 10))
        
        # Dorking summary statistics
        content.append(Paragraph("Dorking Summary Statistics", self.styles['SectionHeader']))
        
        stats_data = [
            ["Metric", "Count"],
            ["Total Queries Executed", str(dorking_results.get('total_queries', 0))],
            ["Sensitive Files Found", str(dorking_results.get('sensitive_files_count', 0))],
            ["Login Pages Discovered", str(dorking_results.get('login_pages_count', 0))],
            ["Error Pages Found", str(dorking_results.get('error_pages_count', 0))],
            ["Directory Listings", str(dorking_results.get('directory_listings_count', 0))],
            ["Backup Files Found", str(dorking_results.get('backup_files_count', 0))]
        ]
        
        stats_table = Table(stats_data, colWidths=[3*inch, 2*inch])
        stats_table.setStyle(self._get_table_style())
        content.append(stats_table)
        
        return content
    
    def _create_vulnerability_section(self, vulnerabilities: List[Dict]) -> List:
        """Create vulnerability assessment section"""
        
        content = []
        
        content.append(Paragraph("VULNERABILITY ASSESSMENT", self.styles['CustomSubtitle']))
        
        vuln_overview = """
        Comprehensive vulnerability assessment was conducted using advanced testing methodologies 
        covering OWASP Top 10 vulnerabilities and additional security weaknesses. Each finding 
        has been categorized by severity and potential impact.
        """
        content.append(Paragraph(vuln_overview, self.styles['Normal']))
        content.append(Spacer(1, 15))
        
        # Vulnerability summary
        severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'low')
            severity_counts[severity] += 1
        
        summary_data = [
            ["Severity", "Count", "Risk Level"],
            ["Critical", str(severity_counts['critical']), "Immediate Action Required"],
            ["High", str(severity_counts['high']), "High Priority"],
            ["Medium", str(severity_counts['medium']), "Medium Priority"],
            ["Low", str(severity_counts['low']), "Low Priority"]
        ]
        
        summary_table = Table(summary_data, colWidths=[2*inch, 1*inch, 2*inch])
        summary_table.setStyle(self._get_severity_table_style())
        content.append(summary_table)
        content.append(Spacer(1, 20))
        
        # Detailed vulnerabilities
        content.append(Paragraph("Detailed Vulnerability Findings", self.styles['SectionHeader']))
        
        # Group vulnerabilities by severity
        critical_vulns = [v for v in vulnerabilities if v.get('severity') == 'critical']
        high_vulns = [v for v in vulnerabilities if v.get('severity') == 'high']
        medium_vulns = [v for v in vulnerabilities if v.get('severity') == 'medium']
        
        # Critical vulnerabilities
        if critical_vulns:
            content.append(Paragraph("Critical Vulnerabilities", self.styles['SectionHeader']))
            for vuln in critical_vulns:
                content.extend(self._format_vulnerability(vuln, 'CriticalFinding'))
        
        # High vulnerabilities
        if high_vulns:
            content.append(Paragraph("High Severity Vulnerabilities", self.styles['SectionHeader']))
            for vuln in high_vulns[:5]:  # Limit to 5 for space
                content.extend(self._format_vulnerability(vuln, 'HighFinding'))
        
        # Medium vulnerabilities summary
        if medium_vulns:
            content.append(Paragraph("Medium Severity Vulnerabilities", self.styles['SectionHeader']))
            medium_summary = f"Found {len(medium_vulns)} medium severity vulnerabilities. Key issues include:"
            for vuln in medium_vulns[:3]:  # Show top 3
                medium_summary += f"<br/>• {vuln.get('type', 'Unknown').replace('_', ' ').title()} in {vuln.get('url', 'N/A')}"
            
            content.append(Paragraph(medium_summary, self.styles['MediumFinding']))
        
        return content
    
    def _create_advanced_testing_section(self, advanced_findings: List[Dict]) -> List:
        """Create advanced testing results section"""
        
        content = []
        
        content.append(Paragraph("ADVANCED SECURITY TESTING", self.styles['CustomSubtitle']))
        
        advanced_overview = """
        Advanced security testing methodologies were employed to identify sophisticated 
        attack vectors and security weaknesses. This includes API security testing, 
        cloud security assessment, and business logic vulnerability analysis.
        """
        content.append(Paragraph(advanced_overview, self.styles['Normal']))
        content.append(Spacer(1, 15))
        
        if not advanced_findings:
            content.append(Paragraph("No advanced security issues were identified during testing.", 
                                   self.styles['Normal']))
            return content
        
        # Advanced findings by category
        categories = {}
        for finding in advanced_findings:
            category = finding.get('type', 'Unknown')
            if category not in categories:
                categories[category] = []
            categories[category].append(finding)
        
        for category, findings in categories.items():
            content.append(Paragraph(f"{category.replace('_', ' ').title()}", self.styles['SectionHeader']))
            
            for finding in findings[:3]:  # Limit to 3 per category
                finding_text = f"""
                <b>Issue:</b> {finding.get('description', 'No description available')}<br/>
                <b>URL:</b> {finding.get('url', 'N/A')}<br/>
                <b>Severity:</b> {finding.get('severity', 'Unknown').title()}<br/>
                <b>Impact:</b> {finding.get('impact', 'No impact description')}<br/>
                <b>Remediation:</b> {finding.get('remediation', 'No remediation provided')}<br/>
                """
                
                content.append(Paragraph(finding_text, self.styles['Normal']))
                content.append(Spacer(1, 10))
        
        return content
    
    def _create_risk_assessment_section(self, vulnerabilities: List[Dict], 
                                      advanced_findings: List[Dict]) -> List:
        """Create risk assessment section"""
        
        content = []
        
        content.append(Paragraph("RISK ASSESSMENT", self.styles['CustomSubtitle']))
        
        # Calculate risk metrics
        all_findings = vulnerabilities + advanced_findings
        total_issues = len(all_findings)
        
        risk_score = self._calculate_risk_score(all_findings)
        risk_level = self._calculate_overall_risk(all_findings)
        
        # Risk overview
        risk_overview = f"""
        Based on the comprehensive security assessment, the overall risk profile has been 
        calculated using industry-standard methodologies. The risk assessment considers 
        vulnerability severity, exploitability, and potential business impact.
        
        <br/><br/>
        
        <b>Risk Metrics:</b>
        <br/>• Total Security Issues: {total_issues}
        <br/>• Calculated Risk Score: {risk_score}/100
        <br/>• Overall Risk Level: <font color="{self._get_risk_color(risk_level)}"><b>{risk_level}</b></font>
        """
        
        content.append(Paragraph(risk_overview, self.styles['Normal']))
        content.append(Spacer(1, 20))
        
        # Risk matrix
        content.append(Paragraph("Risk Matrix Analysis", self.styles['SectionHeader']))
        
        # Create risk matrix visualization
        risk_matrix_data = [
            ["Impact \\ Likelihood", "Low", "Medium", "High"],
            ["High", "Medium", "High", "Critical"],
            ["Medium", "Low", "Medium", "High"],
            ["Low", "Low", "Low", "Medium"]
        ]
        
        risk_matrix_table = Table(risk_matrix_data, colWidths=[1.5*inch, 1*inch, 1*inch, 1*inch])
        risk_matrix_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), HexColor('#E5E7EB')),
            ('BACKGROUND', (0, 0), (0, -1), HexColor('#E5E7EB')),
            ('TEXTCOLOR', (0, 0), (-1, -1), black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, HexColor('#D1D5DB')),
            ('FONTSIZE', (0, 0), (-1, -1), 10)
        ]))
        
        content.append(risk_matrix_table)
        content.append(Spacer(1, 20))
        
        # Business impact assessment
        content.append(Paragraph("Business Impact Assessment", self.styles['SectionHeader']))
        
        impact_text = """
        The identified security vulnerabilities pose the following potential business risks:
        
        <br/><br/>
        
        <b>Data Breach Risk:</b> High - Critical vulnerabilities could lead to unauthorized data access<br/>
        <b>Service Disruption:</b> Medium - Some vulnerabilities could impact service availability<br/>
        <b>Reputation Damage:</b> High - Security incidents could damage organizational reputation<br/>
        <b>Compliance Impact:</b> Medium - Vulnerabilities may affect regulatory compliance<br/>
        <b>Financial Impact:</b> Variable - Depends on successful exploitation and response time
        """
        
        content.append(Paragraph(impact_text, self.styles['Normal']))
        
        return content
    
    def _create_recommendations_section(self, vulnerabilities: List[Dict], 
                                      advanced_findings: List[Dict]) -> List:
        """Create recommendations section"""
        
        content = []
        
        content.append(Paragraph("SECURITY RECOMMENDATIONS", self.styles['CustomSubtitle']))
        
        # Immediate actions
        content.append(Paragraph("Immediate Actions Required", self.styles['SectionHeader']))
        
        immediate_actions = """
        The following actions should be taken immediately to address critical security risks:
        
        <br/><br/>
        
        1. <b>Patch Critical Vulnerabilities:</b> Address all critical and high-severity vulnerabilities within 24-48 hours
        <br/>2. <b>Review Access Controls:</b> Audit and strengthen authentication and authorization mechanisms
        <br/>3. <b>Enable Security Monitoring:</b> Implement comprehensive logging and real-time threat detection
        <br/>4. <b>Update Security Policies:</b> Review and update incident response procedures
        <br/>5. <b>Conduct Security Training:</b> Provide immediate security awareness training to relevant staff
        """
        
        content.append(Paragraph(immediate_actions, self.styles['Normal']))
        content.append(Spacer(1, 20))
        
        # Short-term recommendations
        content.append(Paragraph("Short-Term Recommendations (1-3 months)", self.styles['SectionHeader']))
        
        short_term = """
        1. <b>Web Application Firewall (WAF):</b> Deploy and configure WAF with custom rules
        <br/>2. <b>Security Code Review:</b> Implement secure code review processes
        <br/>3. <b>Penetration Testing:</b> Schedule regular penetration testing engagements
        <br/>4. <b>Vulnerability Management:</b> Establish automated vulnerability scanning
        <br/>5. <b>API Security:</b> Implement comprehensive API security controls
        """
        
        content.append(Paragraph(short_term, self.styles['Normal']))
        content.append(Spacer(1, 20))
        
        # Long-term recommendations
        content.append(Paragraph("Long-Term Strategic Recommendations", self.styles['SectionHeader']))
        
        long_term = """
        1. <b>Security Architecture Review:</b> Comprehensive security architecture assessment
        <br/>2. <b>DevSecOps Integration:</b> Integrate security into development lifecycle
        <br/>3. <b>Threat Intelligence:</b> Implement threat intelligence and hunting capabilities
        <br/>4. <b>Security Metrics:</b> Establish security KPIs and regular reporting
        <br/>5. <b>Incident Response:</b> Develop and test comprehensive incident response plans
        """
        
        content.append(Paragraph(long_term, self.styles['Normal']))
        
        return content
    
    def _create_technical_appendix(self, target_domain: str) -> List:
        """Create technical appendix"""
        
        content = []
        
        content.append(Paragraph("TECHNICAL APPENDIX", self.styles['CustomSubtitle']))
        
        # Testing methodology
        content.append(Paragraph("Testing Methodology", self.styles['SectionHeader']))
        
        methodology_text = """
        <b>Elite Web Hunter v3.0 Testing Framework:</b>
        
        <br/><br/>
        
        <b>Phase 1 - Intelligence Gathering:</b>
        <br/>• Passive DNS enumeration and subdomain discovery
        <br/>• WHOIS and domain registration analysis
        <br/>• Certificate transparency log analysis
        <br/>• Social media and public database reconnaissance
        
        <br/><br/>
        
        <b>Phase 2 - Google Dorking:</b>
        <br/>• Systematic search engine reconnaissance
        <br/>• Sensitive file and directory discovery
        <br/>• Error page and debug information gathering
        <br/>• Technology stack fingerprinting
        
        <br/><br/>
        
        <b>Phase 3 - Vulnerability Assessment:</b>
        <br/>• OWASP Top 10 comprehensive testing
        <br/>• Injection vulnerability testing (SQL, NoSQL, Command, XXE)
        <br/>• Cross-site scripting (XSS) analysis
        <br/>• Authentication and authorization testing
        
        <br/><br/>
        
        <b>Phase 4 - Advanced Testing:</b>
        <br/>• API security assessment (REST, GraphQL)
        <br/>• Business logic vulnerability analysis
        <br/>• Cloud security configuration review
        <br/>• Container and infrastructure security testing
        """
        
        content.append(Paragraph(methodology_text, self.styles['Normal']))
        content.append(Spacer(1, 20))
        
        # Tools and techniques
        content.append(Paragraph("Tools and Techniques", self.styles['SectionHeader']))
        
        tools_text = """
        <b>Primary Tools:</b>
        <br/>• Elite Web Hunter v3.0 (Custom AI-Enhanced Framework)
        <br/>• Advanced Google Dorking Engine
        <br/>• Professional Vulnerability Scanner
        <br/>• OSINT Intelligence Gathering Suite
        
        <br/><br/>
        
        <b>Testing Techniques:</b>
        <br/>• Manual verification of automated findings
        <br/>• Context-aware payload generation
        <br/>• AI-enhanced vulnerability classification
        <br/>• Business logic testing methodologies
        """
        
        content.append(Paragraph(tools_text, self.styles['Normal']))
        content.append(Spacer(1, 20))
        
        # Disclaimer
        content.append(Paragraph("Disclaimer", self.styles['SectionHeader']))
        
        disclaimer_text = """
        This security assessment was conducted in accordance with ethical hacking principles 
        and authorized testing scope. All testing was performed using passive and non-intrusive 
        methods to minimize impact on target systems. The findings in this report are based 
        on the system state at the time of testing and should be re-verified periodically.
        
        <br/><br/>
        
        The recommendations provided are general security best practices and should be 
        evaluated within the context of the organization's specific environment and 
        business requirements.
        """
        
        content.append(Paragraph(disclaimer_text, self.styles['Normal']))
        
        return content
    
    def _format_vulnerability(self, vuln: Dict, style_name: str) -> List:
        """Format individual vulnerability for display"""
        
        content = []
        
        vuln_text = f"""
        <b>{vuln.get('type', 'Unknown Vulnerability').replace('_', ' ').title()}</b>
        <br/><b>URL:</b> {vuln.get('url', 'N/A')}
        <br/><b>Severity:</b> {vuln.get('severity', 'Unknown').title()}
        <br/><b>Description:</b> {vuln.get('description', 'No description available')}
        <br/><b>Impact:</b> {vuln.get('impact', 'No impact description')}
        <br/><b>Remediation:</b> {vuln.get('remediation', 'No remediation provided')}
        """
        
        if vuln.get('cwe'):
            vuln_text += f"<br/><b>CWE:</b> {vuln['cwe']}"
        
        if vuln.get('owasp'):
            vuln_text += f"<br/><b>OWASP:</b> {vuln['owasp']}"
        
        content.append(Paragraph(vuln_text, self.styles[style_name]))
        content.append(Spacer(1, 15))
        
        return content
    
    def _get_table_style(self) -> TableStyle:
        """Get standard table style"""
        
        return TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), HexColor('#E5E7EB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), HexColor('#F9FAFB')),
            ('GRID', (0, 0), (-1, -1), 1, HexColor('#D1D5DB')),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#FFFFFF'), HexColor('#F9FAFB')])
        ])
    
    def _get_severity_table_style(self) -> TableStyle:
        """Get severity-specific table style"""
        
        return TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), HexColor('#374151')),
            ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#FFFFFF')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (0, 1), HexColor('#DC2626')),  # Critical
            ('BACKGROUND', (0, 2), (0, 2), HexColor('#EA580C')),  # High
            ('BACKGROUND', (0, 3), (0, 3), HexColor('#D97706')),  # Medium
            ('BACKGROUND', (0, 4), (0, 4), HexColor('#059669')),  # Low
            ('TEXTCOLOR', (0, 1), (0, 4), HexColor('#FFFFFF')),
            ('GRID', (0, 0), (-1, -1), 1, HexColor('#D1D5DB')),
            ('FONTSIZE', (0, 1), (-1, -1), 10)
        ])
    
    def _calculate_risk_score(self, findings: List[Dict]) -> int:
        """Calculate numerical risk score"""
        
        score = 0
        for finding in findings:
            severity = finding.get('severity', 'low')
            if severity == 'critical':
                score += 10
            elif severity == 'high':
                score += 7
            elif severity == 'medium':
                score += 4
            elif severity == 'low':
                score += 1
        
        return min(score, 100)  # Cap at 100
    
    def _calculate_overall_risk(self, findings: List[Dict]) -> str:
        """Calculate overall risk level"""
        
        critical_count = len([f for f in findings if f.get('severity') == 'critical'])
        high_count = len([f for f in findings if f.get('severity') == 'high'])
        
        if critical_count > 0:
            return 'CRITICAL'
        elif high_count > 3:
            return 'HIGH'
        elif high_count > 0:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _get_risk_color(self, risk_level: str) -> str:
        """Get color for risk level"""
        
        colors = {
            'CRITICAL': '#DC2626',
            'HIGH': '#EA580C',
            'MEDIUM': '#D97706',
            'LOW': '#059669'
        }
        return colors.get(risk_level, '#6B7280')
    
    def _create_signature_section(self) -> List:
        """Create signature section with analyst information"""
        
        content = []
        
        # Section header
        content.append(Paragraph("Security Assessment Certification", self.styles['SectionHeader']))
        content.append(Spacer(1, 20))
        
        # Signature content
        signature_html = f"""
        <p>This comprehensive security assessment was conducted using Elite Web Hunter v3.0, 
        an advanced AI-powered security testing framework designed for professional penetration testing 
        and vulnerability assessment.</p>
        
        <p><b>Assessment Conducted By:</b> sivaaditya<br/>
        <b>Date:</b> {datetime.now().strftime("%B %d, %Y")}<br/>
        <b>Framework:</b> Elite Web Hunter v3.0<br/>
        <b>Assessment Type:</b> Automated Security Testing with Manual Verification</p>
        
        <p><i>This report contains confidential information and should be treated with appropriate security measures.
        Distribution should be limited to authorized personnel only.</i></p>
        
        <p style="text-align: center;"><b>--- End of Report ---</b></p>
        """
        
        content.append(Paragraph(signature_html, self.styles['Normal']))
        
        return content


async def create_sample_pdf_report(target_domain: str, output_dir: str) -> str:
    """Create a sample PDF report for demonstration"""
    
    # Sample data for demonstration
    intelligence = {
        'domain_info': {
            'domain': target_domain,
            'registrar': 'Example Registrar',
            'creation_date': '2020-01-01',
            'expiration_date': '2025-01-01',
            'name_servers': ['ns1.example.com', 'ns2.example.com']
        },
        'subdomains': [
            f'www.{target_domain}',
            f'api.{target_domain}',
            f'admin.{target_domain}',
            f'mail.{target_domain}',
            f'ftp.{target_domain}'
        ],
        'technologies': {
            'web_server': ['Apache 2.4.41'],
            'programming_language': ['PHP 7.4.3'],
            'database': ['MySQL 5.7.29'],
            'cms': ['WordPress 5.8.3']
        },
        'sources': ['DNS', 'Certificate Transparency', 'Search Engines']
    }
    
    dorking_results = {
        'total_queries': 150,
        'sensitive_files_count': 12,
        'login_pages_count': 8,
        'error_pages_count': 5,
        'directory_listings_count': 3,
        'backup_files_count': 2,
        'categories': {
            'sensitive_files': {
                'findings': [
                    {'query': 'site:example.com filetype:sql', 'result_count': 3, 'risk_level': 'High'},
                    {'query': 'site:example.com filetype:log', 'result_count': 5, 'risk_level': 'Medium'}
                ],
                'sensitive_files': [
                    {'url': f'https://{target_domain}/backup.sql', 'type': 'Database Backup'},
                    {'url': f'https://{target_domain}/error.log', 'type': 'Error Log'}
                ]
            }
        }
    }
    
    vulnerabilities = [
        {
            'type': 'sql_injection',
            'severity': 'critical',
            'url': f'https://{target_domain}/login.php?id=1',
            'description': 'SQL injection vulnerability in login form',
            'impact': 'Database compromise and data exfiltration',
            'remediation': 'Use parameterized queries',
            'cwe': 'CWE-89',
            'owasp': 'A03:2021 – Injection'
        },
        {
            'type': 'reflected_xss',
            'severity': 'high',
            'url': f'https://{target_domain}/search.php?q=<script>alert(1)</script>',
            'description': 'Reflected XSS in search functionality',
            'impact': 'Session hijacking and credential theft',
            'remediation': 'Implement output encoding and CSP',
            'cwe': 'CWE-79',
            'owasp': 'A03:2021 – Injection'
        }
    ]
    
    advanced_findings = [
        {
            'type': 'api_security',
            'severity': 'medium',
            'url': f'https://{target_domain}/api/v1/users',
            'description': 'API endpoint without authentication',
            'impact': 'Information disclosure',
            'remediation': 'Implement API authentication'
        }
    ]
    
    # Generate PDF
    pdf_generator = PDFReportGenerator()
    pdf_path = await pdf_generator.generate_comprehensive_pdf_report(
        target_domain, intelligence, dorking_results, 
        vulnerabilities, advanced_findings, output_dir
    )
    
    return pdf_path
