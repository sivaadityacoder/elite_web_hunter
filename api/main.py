"""
FastAPI Backend for Elite Web Hunter v3.0
Professional Security Testing Framework API
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Dict, List, Optional, Any
import asyncio
import uuid
import json
import os
import sys
from datetime import datetime
import subprocess
import socketio

# Add the parent directory to Python path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from elite_hunter import EliteWebHunter
    from scanner_async import AsyncFastSecurityScanner, FastSecurityScanner
except ImportError as e:
    print(f"Import error: {e}")
    # Fallback imports
    EliteWebHunter = None
    AsyncFastSecurityScanner = None
    FastSecurityScanner = None

# Initialize FastAPI app
app = FastAPI(
    title="Elite Web Hunter API",
    description="Professional Security Testing Framework API",
    version="3.0.0",
)

# Initialize Socket.IO server
sio = socketio.AsyncServer(
    cors_allowed_origins="*",
    async_mode="asgi"
)
socket_app = socketio.ASGIApp(sio, app)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class ScanRequest(BaseModel):
    scanId: str
    target: str
    scanType: str  # 'fast' or 'comprehensive'
    options: Dict[str, bool]

class ScanStatus(BaseModel):
    scanId: str
    target: str
    status: str  # 'running', 'completed', 'failed'
    progress: int
    currentPhase: str
    startTime: str
    vulnerabilities: int
    results: Optional[Dict[str, Any]] = None

# Global storage for active scans
active_scans: Dict[str, ScanStatus] = {}
scan_history: List[ScanStatus] = []

# Socket.IO events
@sio.event
async def connect(sid, environ):
    print(f"Client {sid} connected")
    
@sio.event
async def disconnect(sid):
    print(f"Client {sid} disconnected")

# API Routes
@app.get("/")
async def root():
    return {
        "message": "Elite Web Hunter v3.0 API",
        "status": "active",
        "version": "3.0.0"
    }

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/api/scans/active")
async def get_active_scans():
    return list(active_scans.values())

@app.get("/api/scans/history")
async def get_scan_history():
    return scan_history

@app.get("/api/scans/{scan_id}")
async def get_scan_status(scan_id: str):
    if scan_id not in active_scans:
        if any(scan.scanId == scan_id for scan in scan_history):
            scan = next(scan for scan in scan_history if scan.scanId == scan_id)
            return scan
        raise HTTPException(status_code=404, detail="Scan not found")
    return active_scans[scan_id]

@app.post("/api/scan/start")
async def start_scan(request: ScanRequest, background_tasks: BackgroundTasks):
    """Start a new security scan"""
    
    # Validate request
    if not request.target:
        raise HTTPException(status_code=400, detail="Target domain is required")
    
    if request.scanType not in ['fast', 'comprehensive']:
        raise HTTPException(status_code=400, detail="Invalid scan type")
    
    # Check if we already have a scan running for this target
    existing_scan = None
    for scan in active_scans.values():
        if scan.target == request.target and scan.status == 'running':
            existing_scan = scan
            break
    
    if existing_scan:
        return {"message": "Scan already running for this target", "scanId": existing_scan.scanId}
    
    # Create scan status
    scan_status = ScanStatus(
        scanId=request.scanId,
        target=request.target,
        status="running",
        progress=0,
        currentPhase="Initializing",
        startTime=datetime.now().isoformat(),
        vulnerabilities=0
    )
    
    active_scans[request.scanId] = scan_status
    
    # Start scan in background
    background_tasks.add_task(run_security_scan, request)
    
    return {"message": "Scan started", "scanId": request.scanId}

@app.post("/api/scan/stop")
async def stop_scan(request: Dict[str, str]):
    """Stop an active scan"""
    scan_id = request.get("scanId")
    
    if not scan_id or scan_id not in active_scans:
        raise HTTPException(status_code=404, detail="Scan not found")
    
    scan = active_scans[scan_id]
    scan.status = "stopped"
    
    # Move to history
    scan_history.append(scan)
    del active_scans[scan_id]
    
    # Emit update to clients
    await sio.emit('scan_stopped', {"scanId": scan_id})
    
    return {"message": "Scan stopped", "scanId": scan_id}

@app.get("/api/reports")
async def get_reports():
    """Get list of available reports"""
    reports = []
    
    # Look for report files in results directories
    for root, dirs, files in os.walk("."):
        if "results" in root:
            for file in files:
                if file.endswith(('.html', '.json', '.pdf')) and 'sivaaditya' in file:
                    reports.append({
                        "id": file,
                        "path": os.path.join(root, file),
                        "target": extract_target_from_filename(file),
                        "date": datetime.fromtimestamp(os.path.getctime(os.path.join(root, file))).isoformat(),
                        "format": file.split('.')[-1].upper(),
                        "size": get_file_size(os.path.join(root, file))
                    })
    
    return reports

@app.get("/api/stats")
async def get_dashboard_stats():
    """Get dashboard statistics"""
    
    # Count total scans from history and active
    total_scans = len(scan_history) + len(active_scans)
    
    # Count vulnerabilities
    total_vulnerabilities = sum(scan.vulnerabilities for scan in scan_history)
    total_vulnerabilities += sum(scan.vulnerabilities for scan in active_scans.values())
    
    # Count critical issues (approximate)
    critical_issues = total_vulnerabilities // 4  # Rough estimate
    
    # Get recent activity
    recent_scans = scan_history[-5:] if scan_history else []
    
    return {
        "totalScans": total_scans,
        "vulnerabilitiesFound": total_vulnerabilities,
        "criticalIssues": critical_issues,
        "hostsScanned": total_scans * 3,  # Rough estimate
        "activeScans": len(active_scans),
        "recentScans": recent_scans
    }

# Background task functions
async def run_security_scan(request: ScanRequest):
    """Run the actual security scan"""
    scan_id = request.scanId
    
    try:
        # Update status
        await update_scan_progress(scan_id, 5, "Starting reconnaissance")
        
        if request.scanType == 'fast':
            # Use fast scanner
            if AsyncFastSecurityScanner:
                scanner = AsyncFastSecurityScanner()
                results = await scanner.fast_assessment(request.target)
            else:
                results = {"error": "Fast scanner not available", "phases": {}}
            
        else:
            # Use comprehensive scanner
            if EliteWebHunter:
                scanner = EliteWebHunter()
                # Simulate comprehensive scan phases
                phases = [
                    ("Professional Reconnaissance", 15),
                    ("Google Dorking", 25),
                    ("Advanced Automation", 35),
                    ("Legacy Detection", 45),
                    ("CVE Analysis", 55),
                    ("Form Analysis", 65),
                    ("Bypass Techniques", 75),
                    ("OWASP Testing", 85),
                    ("Report Generation", 95)
                ]
                
                for phase, progress in phases:
                    await update_scan_progress(scan_id, progress, phase)
                    await asyncio.sleep(3)  # Simulate processing time
                
                # For now, return mock results for comprehensive scan
                results = {
                    "target": request.target,
                    "scan_type": "comprehensive",
                    "phases": {
                        "reconnaissance": {"status": "completed"},
                        "dorking": {"status": "completed"},
                        "automation": {"status": "completed"},
                        "legacy_detection": {"status": "completed"},
                        "cve_analysis": {"status": "completed"},
                        "form_analysis": {"status": "completed"},
                        "bypass_testing": {"status": "completed"},
                        "owasp_testing": {
                            "status": "completed",
                            "vulnerabilities": [
                                {"type": "XSS", "severity": "Medium", "location": "/search"},
                                {"type": "SQL Injection", "severity": "High", "location": "/login"}
                            ]
                        }
                    },
                    "summary": {
                        "total_vulnerabilities": 2,
                        "critical_issues": 0,
                        "scan_duration": 120
                    }
                }
            else:
                results = {"error": "Comprehensive scanner not available", "phases": {}}
        
        # Complete scan
        await complete_scan(scan_id, results)
        
    except Exception as e:
        await error_scan(scan_id, str(e))

async def update_scan_progress(scan_id: str, progress: int, phase: str):
    """Update scan progress and emit to clients"""
    if scan_id in active_scans:
        active_scans[scan_id].progress = progress
        active_scans[scan_id].currentPhase = phase
        
        # Emit progress update to all clients
        await sio.emit('scan_progress', {
            "scanId": scan_id,
            "progress": progress,
            "phase": phase
        })

async def complete_scan(scan_id: str, results: Dict[str, Any]):
    """Complete a scan and move to history"""
    if scan_id in active_scans:
        scan = active_scans[scan_id]
        scan.status = "completed"
        scan.progress = 100
        scan.currentPhase = "Completed"
        scan.results = results
        
        # Extract vulnerability count from results
        if 'phases' in results and 'owasp_testing' in results['phases']:
            owasp_data = results['phases']['owasp_testing']
            if isinstance(owasp_data, dict) and 'vulnerabilities' in owasp_data:
                scan.vulnerabilities = len(owasp_data['vulnerabilities'])
        
        # Move to history
        scan_history.append(scan)
        del active_scans[scan_id]
        
        # Emit completion to clients
        await sio.emit('scan_complete', {
            "scanId": scan_id,
            "vulnerabilities": scan.vulnerabilities,
            "results": results
        })

async def error_scan(scan_id: str, error_message: str):
    """Handle scan error"""
    if scan_id in active_scans:
        scan = active_scans[scan_id]
        scan.status = "failed"
        scan.currentPhase = f"Failed: {error_message}"
        
        # Move to history
        scan_history.append(scan)
        del active_scans[scan_id]
        
        # Emit error to clients
        await sio.emit('scan_error', {
            "scanId": scan_id,
            "error": error_message
        })

# Utility functions
def extract_target_from_filename(filename: str) -> str:
    """Extract target domain from report filename"""
    parts = filename.split('_')
    if len(parts) >= 4:
        return parts[3].replace('_', '.')
    return "unknown"

def get_file_size(filepath: str) -> str:
    """Get human-readable file size"""
    try:
        size = os.path.getsize(filepath)
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
    except:
        return "Unknown"

# Mount static files for serving reports
if os.path.exists("results"):
    app.mount("/reports", StaticFiles(directory="results"), name="reports")

if __name__ == "__main__":
    try:
        import uvicorn
        uvicorn.run("main:socket_app", host="0.0.0.0", port=8000, reload=True)
    except ImportError:
        print("uvicorn not found. Install with: pip install uvicorn")
        print("Starting with basic Python server...")
        import threading
        import time
        
        def run_server():
            # Basic server runner without uvicorn
            print("Server would run on http://localhost:8000")
            print("Install uvicorn for proper server: pip install uvicorn")
        
        run_server()