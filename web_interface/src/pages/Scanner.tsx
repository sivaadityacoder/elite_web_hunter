import React, { useState, useEffect } from 'react';
import {
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  TextField,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  LinearProgress,
  List,
  ListItem,
  ListItemText,
  Chip,
  Alert,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  IconButton,
  useTheme,
  alpha,
  Paper,
} from '@mui/material';
import {
  PlayArrow,
  Stop,
  Security,
  Speed,
  Warning,
  CheckCircle,
  Error as ErrorIcon,
  Timeline,
  Settings,
  Refresh,
} from '@mui/icons-material';
import io from 'socket.io-client';

interface ScanConfig {
  target: string;
  scanType: 'fast' | 'comprehensive';
  options: {
    googleDorking: boolean;
    owaspTesting: boolean;
    cveChecking: boolean;
    legacyDetection: boolean;
  };
}

interface ScanResult {
  id: string;
  target: string;
  status: 'running' | 'completed' | 'failed';
  progress: number;
  vulnerabilities: number;
  startTime: string;
  endTime?: string;
  currentPhase: string;
  results?: any;
}

const Scanner: React.FC = () => {
  const theme = useTheme();
  const [scanConfig, setScanConfig] = useState<ScanConfig>({
    target: '',
    scanType: 'fast',
    options: {
      googleDorking: true,
      owaspTesting: true,
      cveChecking: true,
      legacyDetection: true,
    },
  });

  const [activeScans, setActiveScans] = useState<ScanResult[]>([]);
  const [scanHistory, setScanHistory] = useState<ScanResult[]>([]);
  const [isScanning, setIsScanning] = useState(false);
  const [socket, setSocket] = useState<any>(null);
  const [selectedScan, setSelectedScan] = useState<ScanResult | null>(null);

  useEffect(() => {
    // Initialize WebSocket connection
    const newSocket = io('http://localhost:8000');
    setSocket(newSocket);

    newSocket.on('scan_progress', (data: any) => {
      updateScanProgress(data);
    });

    newSocket.on('scan_complete', (data: any) => {
      completeScan(data);
    });

    newSocket.on('scan_error', (data: any) => {
      errorScan(data);
    });

    return () => {
      newSocket.close();
    };
  }, []);

  const updateScanProgress = (data: any) => {
    setActiveScans(prev => 
      prev.map(scan => 
        scan.id === data.scanId 
          ? { ...scan, progress: data.progress, currentPhase: data.phase }
          : scan
      )
    );
  };

  const completeScan = (data: any) => {
    setActiveScans(prev => prev.filter(scan => scan.id !== data.scanId));
    setScanHistory(prev => [...prev, {
      ...data,
      status: 'completed',
      endTime: new Date().toISOString(),
    }]);
    setIsScanning(false);
  };

  const errorScan = (data: any) => {
    setActiveScans(prev => 
      prev.map(scan => 
        scan.id === data.scanId 
          ? { ...scan, status: 'failed' }
          : scan
      )
    );
    setIsScanning(false);
  };

  const startScan = async () => {
    if (!scanConfig.target) {
      alert('Please enter a target domain');
      return;
    }

    setIsScanning(true);
    
    const newScan: ScanResult = {
      id: Date.now().toString(),
      target: scanConfig.target,
      status: 'running',
      progress: 0,
      vulnerabilities: 0,
      startTime: new Date().toISOString(),
      currentPhase: 'Initializing',
    };

    setActiveScans(prev => [...prev, newScan]);

    try {
      const response = await fetch('/api/scan/start', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          scanId: newScan.id,
          target: scanConfig.target,
          scanType: scanConfig.scanType,
          options: scanConfig.options,
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to start scan');
      }
    } catch (error) {
      console.error('Error starting scan:', error);
      setIsScanning(false);
      setActiveScans(prev => prev.filter(scan => scan.id !== newScan.id));
    }
  };

  const stopScan = async (scanId: string) => {
    try {
      await fetch('/api/scan/stop', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ scanId }),
      });

      setActiveScans(prev => prev.filter(scan => scan.id !== scanId));
    } catch (error) {
      console.error('Error stopping scan:', error);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return theme.palette.success.main;
      case 'running': return theme.palette.warning.main;
      case 'failed': return theme.palette.error.main;
      default: return theme.palette.grey[500];
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed': return <CheckCircle />;
      case 'running': return <Timeline />;
      case 'failed': return <ErrorIcon />;
      default: return <Security />;
    }
  };

  return (
    <Box sx={{ flexGrow: 1 }}>
      <Typography variant="h1" gutterBottom sx={{ mb: 4, textAlign: 'center' }}>
        Security Scanner
      </Typography>

      {/* Scan Configuration */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h2" gutterBottom>
                Scan Configuration
              </Typography>
              
              <Box sx={{ mb: 3 }}>
                <TextField
                  fullWidth
                  label="Target Domain"
                  placeholder="example.com"
                  value={scanConfig.target}
                  onChange={(e) => setScanConfig(prev => ({ ...prev, target: e.target.value }))}
                  sx={{ mb: 2 }}
                />
                
                <FormControl fullWidth sx={{ mb: 2 }}>
                  <InputLabel>Scan Type</InputLabel>
                  <Select
                    value={scanConfig.scanType}
                    label="Scan Type"
                    onChange={(e) => setScanConfig(prev => ({ ...prev, scanType: e.target.value as 'fast' | 'comprehensive' }))}
                  >
                    <MenuItem value="fast">
                      <Box sx={{ display: 'flex', alignItems: 'center' }}>
                        <Speed sx={{ mr: 1 }} />
                        Fast Scan (&lt; 5 minutes)
                      </Box>
                    </MenuItem>
                    <MenuItem value="comprehensive">
                      <Box sx={{ display: 'flex', alignItems: 'center' }}>
                        <Security sx={{ mr: 1 }} />
                        Comprehensive Scan (20+ minutes)
                      </Box>
                    </MenuItem>
                  </Select>
                </FormControl>

                <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap', mb: 3 }}>
                  <Button
                    variant="contained"
                    size="large"
                    startIcon={<PlayArrow />}
                    onClick={startScan}
                    disabled={isScanning || !scanConfig.target}
                    sx={{ minWidth: 150 }}
                  >
                    Start Scan
                  </Button>
                  
                  <Button
                    variant="outlined"
                    size="large"
                    startIcon={<Settings />}
                    disabled={isScanning}
                  >
                    Advanced Options
                  </Button>
                </Box>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h2" gutterBottom>
                Scan Info
              </Typography>
              
              <Box sx={{ mb: 2 }}>
                <Typography variant="body2" color="text.secondary">
                  Estimated Time:
                </Typography>
                <Typography variant="h6">
                  {scanConfig.scanType === 'fast' ? '< 5 minutes' : '20-30 minutes'}
                </Typography>
              </Box>

              <Box sx={{ mb: 2 }}>
                <Typography variant="body2" color="text.secondary">
                  Tests Included:
                </Typography>
                <Box sx={{ mt: 1 }}>
                  <Chip label="OWASP Top 10" size="small" sx={{ mr: 1, mb: 1 }} />
                  <Chip label="CVE Database" size="small" sx={{ mr: 1, mb: 1 }} />
                  <Chip label="Legacy Detection" size="small" sx={{ mr: 1, mb: 1 }} />
                  {scanConfig.scanType === 'comprehensive' && (
                    <>
                      <Chip label="Google Dorking" size="small" sx={{ mr: 1, mb: 1 }} />
                      <Chip label="Advanced Bypass" size="small" sx={{ mr: 1, mb: 1 }} />
                    </>
                  )}
                </Box>
              </Box>

              <Alert severity="info" sx={{ mt: 2 }}>
                All scans are performed with responsible disclosure practices
              </Alert>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Active Scans */}
      {activeScans.length > 0 && (
        <Card sx={{ mb: 4 }}>
          <CardContent>
            <Typography variant="h2" gutterBottom>
              Active Scans
            </Typography>
            
            <List>
              {activeScans.map((scan) => (
                <ListItem key={scan.id}>
                  <Paper
                    sx={{
                      width: '100%',
                      p: 2,
                      background: alpha(theme.palette.background.paper, 0.8),
                      border: `1px solid ${alpha(theme.palette.primary.main, 0.2)}`,
                    }}
                  >
                    <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 2 }}>
                      <Box sx={{ display: 'flex', alignItems: 'center' }}>
                        {getStatusIcon(scan.status)}
                        <Box sx={{ ml: 2 }}>
                          <Typography variant="h6">{scan.target}</Typography>
                          <Typography variant="body2" color="text.secondary">
                            {scan.currentPhase}
                          </Typography>
                        </Box>
                      </Box>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                        <Typography variant="body2">
                          {scan.progress}%
                        </Typography>
                        <IconButton
                          color="error"
                          onClick={() => stopScan(scan.id)}
                          size="small"
                        >
                          <Stop />
                        </IconButton>
                      </Box>
                    </Box>
                    <LinearProgress
                      variant="determinate"
                      value={scan.progress}
                      sx={{
                        height: 8,
                        borderRadius: 4,
                        '& .MuiLinearProgress-bar': {
                          background: `linear-gradient(90deg, ${theme.palette.primary.main}, ${theme.palette.secondary.main})`,
                        },
                      }}
                    />
                  </Paper>
                </ListItem>
              ))}
            </List>
          </CardContent>
        </Card>
      )}

      {/* Scan History */}
      <Card>
        <CardContent>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
            <Typography variant="h2">
              Scan History
            </Typography>
            <IconButton>
              <Refresh />
            </IconButton>
          </Box>
          
          <List>
            {scanHistory.map((scan) => (
              <ListItem key={scan.id}>
                <Paper
                  sx={{
                    width: '100%',
                    p: 2,
                    background: alpha(theme.palette.background.paper, 0.8),
                    border: `1px solid ${alpha(theme.palette.primary.main, 0.2)}`,
                    cursor: 'pointer',
                    '&:hover': {
                      borderColor: theme.palette.primary.main,
                    },
                  }}
                  onClick={() => setSelectedScan(scan)}
                >
                  <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                    <Box sx={{ display: 'flex', alignItems: 'center' }}>
                      {getStatusIcon(scan.status)}
                      <Box sx={{ ml: 2 }}>
                        <Typography variant="h6">{scan.target}</Typography>
                        <Typography variant="body2" color="text.secondary">
                          Started: {new Date(scan.startTime).toLocaleString()}
                        </Typography>
                      </Box>
                    </Box>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                      <Chip
                        label={`${scan.vulnerabilities} vulnerabilities`}
                        color={scan.vulnerabilities > 10 ? 'error' : scan.vulnerabilities > 0 ? 'warning' : 'success'}
                        size="small"
                      />
                      <Chip
                        label={scan.status}
                        sx={{ 
                          bgcolor: getStatusColor(scan.status),
                          color: '#fff',
                        }}
                        size="small"
                      />
                    </Box>
                  </Box>
                </Paper>
              </ListItem>
            ))}
          </List>
        </CardContent>
      </Card>

      {/* Scan Details Dialog */}
      <Dialog
        open={!!selectedScan}
        onClose={() => setSelectedScan(null)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          Scan Results: {selectedScan?.target}
        </DialogTitle>
        <DialogContent>
          {selectedScan && (
            <Box>
              <Typography variant="body1" gutterBottom>
                Scan completed with {selectedScan.vulnerabilities} vulnerabilities found.
              </Typography>
              {/* Add detailed results here */}
            </Box>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setSelectedScan(null)}>
            Close
          </Button>
          <Button variant="contained">
            View Full Report
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Scanner;