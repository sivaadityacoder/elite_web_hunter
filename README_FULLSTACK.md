# Elite Web Hunter v3.0 - Full Stack Security Testing Framework

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![React](https://img.shields.io/badge/React-18.0+-61dafb.svg)](https://reactjs.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009639.svg)](https://fastapi.tiangolo.com)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-3178c6.svg)](https://typescriptlang.org)

A professional-grade security testing framework with a modern React-based web interface and FastAPI backend.

## 🚀 Features

### Backend (Python/FastAPI)
- **Fast Mode Scanner**: Sub-5-minute comprehensive security assessments
- **Full Mode Scanner**: In-depth security analysis with advanced techniques
- **Real-time WebSocket Communication**: Live scan progress updates
- **RESTful API**: Complete API for scan management and results
- **Professional Reporting**: Detailed HTML, JSON, and PDF reports

### Frontend (React/TypeScript)
- **Modern Dashboard**: Interactive charts and real-time statistics
- **Live Scanner Interface**: Real-time scan progress with WebSocket integration
- **Report Management**: View and download scan results
- **Dark Cybersecurity Theme**: Professional UI with neon green accents
- **Responsive Design**: Works on desktop, tablet, and mobile

### Security Testing Capabilities
- **OWASP Top 10 Testing**: Comprehensive vulnerability scanning
- **CVE Database Integration**: Latest vulnerability detection
- **Google Dorking**: Advanced reconnaissance techniques
- **Legacy System Detection**: Identify outdated components
- **Form Analysis**: Automated form testing and bypass techniques
- **Professional Bypass**: Advanced security testing methods

## 🛠️ Quick Setup

### One-Command Setup
```bash
# Clone and setup everything
git clone <your-repo>
cd elite_web_hunter
./setup.sh
```

### Manual Setup

#### Backend Setup
```bash
cd api
pip install -r requirements.txt
```

#### Frontend Setup
```bash
cd web_interface
npm install
```

## 🚀 Running the Application

### Start Full Stack (Recommended)
```bash
./start_fullstack.sh
```

### Start Components Separately
```bash
# Backend only
./start_backend.sh

# Frontend only
./start_frontend.sh
```

## 🌐 Access URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Real-time Updates**: WebSocket on ws://localhost:8000

## 💻 Usage

### Web Interface
1. Open http://localhost:3000
2. Navigate to the Scanner page
3. Enter your target domain
4. Select scan type (Fast or Comprehensive)
5. Monitor real-time progress
6. View results in the Reports section

### API Usage
```python
import requests

# Start a scan
response = requests.post("http://localhost:8000/api/scan/start", json={
    "scanId": "unique-scan-id",
    "target": "example.com",
    "scanType": "fast",
    "options": {
        "enableDorking": True,
        "enableCVE": True,
        "enableOWASP": True
    }
})

# Check scan status
status = requests.get(f"http://localhost:8000/api/scans/{scan_id}")
```

### Command Line (Legacy)
```bash
# Fast scan
python elite_hunter_fast.py

# Comprehensive scan
python elite_hunter.py
```

## 📊 Dashboard Features

- **Real-time Statistics**: Live scan counts and vulnerability metrics
- **Interactive Charts**: Scan history and vulnerability trends
- **Active Scan Monitoring**: Track running scans in real-time
- **Recent Activity**: View latest scan results
- **System Status**: Monitor backend health and performance

## 🔧 API Endpoints

### Scan Management
- `POST /api/scan/start` - Start new scan
- `POST /api/scan/stop` - Stop running scan
- `GET /api/scans/active` - Get active scans
- `GET /api/scans/history` - Get scan history
- `GET /api/scans/{id}` - Get specific scan

### Reports & Data
- `GET /api/reports` - List available reports
- `GET /api/stats` - Dashboard statistics
- `GET /api/health` - System health check

### WebSocket Events
- `scan_progress` - Real-time progress updates
- `scan_complete` - Scan completion notification
- `scan_error` - Error notifications

## 🎨 UI Components

### Dashboard
- Statistics cards with real-time data
- Interactive charts using Recharts
- Recent scans table
- System status indicators

### Scanner
- Target input with validation
- Scan type selection
- Options configuration
- Real-time progress bar
- Phase-by-phase updates

### Reports
- Filterable reports list
- Download capabilities
- Report previews
- Export options

### Settings
- Scan configuration
- Theme preferences
- API settings
- Notification preferences

## 🛡️ Security Features

### Reconnaissance
- Professional reconnaissance techniques
- Subdomain enumeration
- Technology fingerprinting
- SSL/TLS analysis

### Vulnerability Detection
- OWASP Top 10 testing
- CVE database scanning
- Legacy system detection
- Form security analysis

### Advanced Testing
- Bypass technique implementation
- Custom payload delivery
- Automated exploitation (educational)
- Report generation

## 📁 Project Structure

```
elite_web_hunter/
├── api/                    # FastAPI Backend
│   ├── main.py            # API server
│   └── requirements.txt   # Python dependencies
├── web_interface/          # React Frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   └── types/         # TypeScript types
│   ├── package.json       # Node dependencies
│   └── tsconfig.json      # TypeScript config
├── core/                  # Core Python modules
├── intelligence/          # Reconnaissance modules
├── exploits/             # Security testing modules
├── modules/              # Feature modules
├── reports/              # Report generation
├── results/              # Scan results
└── scripts/              # Utility scripts
```

## 🔄 Development

### Backend Development
```bash
cd api
uvicorn main:socket_app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development
```bash
cd web_interface
npm start
```

### Adding New Features
1. Backend: Add endpoints in `api/main.py`
2. Frontend: Create components in `web_interface/src/`
3. Update TypeScript types as needed
4. Test WebSocket integration

## 📝 Configuration

### Backend Configuration
- Modify `api/main.py` for API settings
- Update CORS origins for production
- Configure WebSocket settings

### Frontend Configuration
- Update proxy settings in `package.json`
- Modify API endpoints in components
- Customize theme in Material-UI theme provider

## 🎯 Roadmap

- [ ] User authentication and authorization
- [ ] Multi-target scanning capabilities
- [ ] Advanced vulnerability database
- [ ] Custom plugin system
- [ ] Docker containerization
- [ ] Cloud deployment options
- [ ] Mobile application
- [ ] Enterprise features

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📄 License

Professional Security Testing Framework - Educational Use Only

## ⚠️ Disclaimer

This tool is for educational and authorized security testing only. Users are responsible for compliance with applicable laws and regulations.

---

**Elite Web Hunter v3.0** - Professional Security Testing with Modern Web Interface