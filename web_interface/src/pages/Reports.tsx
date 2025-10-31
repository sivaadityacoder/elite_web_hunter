import React, { useState } from 'react';
import {
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  Button,
  Chip,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  useTheme,
  alpha,
  Avatar,
} from '@mui/material';
import {
  Description,
  Download,
  Visibility,
  Share,
  PictureAsPdf,
  Code,
  DataObject,
} from '@mui/icons-material';

interface Report {
  id: string;
  target: string;
  scanDate: string;
  vulnerabilities: number;
  riskLevel: 'low' | 'medium' | 'high' | 'critical';
  formats: string[];
  size: string;
}

const Reports: React.FC = () => {
  const theme = useTheme();
  const [reports] = useState<Report[]>([
    {
      id: '1',
      target: 'testphp.vulnweb.com',
      scanDate: '2025-09-13',
      vulnerabilities: 6,
      riskLevel: 'high',
      formats: ['HTML', 'PDF', 'JSON'],
      size: '2.4 MB',
    },
    {
      id: '2',
      target: 'acet.ac.in',
      scanDate: '2025-09-12',
      vulnerabilities: 12,
      riskLevel: 'critical',
      formats: ['HTML', 'PDF', 'JSON'],
      size: '4.1 MB',
    },
  ]);

  const [selectedReport, setSelectedReport] = useState<Report | null>(null);

  const getRiskColor = (risk: string) => {
    switch (risk) {
      case 'critical': return theme.palette.error.main;
      case 'high': return '#ff8800';
      case 'medium': return theme.palette.warning.main;
      case 'low': return theme.palette.success.main;
      default: return theme.palette.grey[500];
    }
  };

  const getFormatIcon = (format: string) => {
    switch (format) {
      case 'PDF': return <PictureAsPdf />;
      case 'HTML': return <Code />;
      case 'JSON': return <DataObject />;
      default: return <Description />;
    }
  };

  return (
    <Box sx={{ flexGrow: 1 }}>
      <Typography variant="h1" gutterBottom sx={{ mb: 4, textAlign: 'center' }}>
        Security Reports
      </Typography>

      <Grid container spacing={3}>
        {reports.map((report) => (
          <Grid item xs={12} md={6} lg={4} key={report.id}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                  <Avatar sx={{ bgcolor: theme.palette.primary.main, mr: 2 }}>
                    <Description />
                  </Avatar>
                  <Box sx={{ flexGrow: 1 }}>
                    <Typography variant="h6">{report.target}</Typography>
                    <Typography variant="body2" color="text.secondary">
                      {new Date(report.scanDate).toLocaleDateString()}
                    </Typography>
                  </Box>
                </Box>

                <Box sx={{ mb: 2 }}>
                  <Chip
                    label={`${report.vulnerabilities} vulnerabilities`}
                    color={report.vulnerabilities > 10 ? 'error' : 'warning'}
                    size="small"
                    sx={{ mr: 1 }}
                  />
                  <Chip
                    label={report.riskLevel}
                    sx={{ 
                      bgcolor: getRiskColor(report.riskLevel),
                      color: '#fff',
                    }}
                    size="small"
                  />
                </Box>

                <Box sx={{ mb: 2 }}>
                  <Typography variant="body2" color="text.secondary">
                    Available formats:
                  </Typography>
                  <Box sx={{ display: 'flex', gap: 1, mt: 1 }}>
                    {report.formats.map((format) => (
                      <Chip
                        key={format}
                        icon={getFormatIcon(format)}
                        label={format}
                        size="small"
                        variant="outlined"
                      />
                    ))}
                  </Box>
                </Box>

                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <Typography variant="body2" color="text.secondary">
                    Size: {report.size}
                  </Typography>
                  <Box>
                    <IconButton onClick={() => setSelectedReport(report)}>
                      <Visibility />
                    </IconButton>
                    <IconButton>
                      <Download />
                    </IconButton>
                    <IconButton>
                      <Share />
                    </IconButton>
                  </Box>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Report Details Dialog */}
      <Dialog
        open={!!selectedReport}
        onClose={() => setSelectedReport(null)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          Report Details: {selectedReport?.target}
        </DialogTitle>
        <DialogContent>
          {selectedReport && (
            <Box>
              <Typography variant="body1" gutterBottom>
                Security assessment report for {selectedReport.target}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Generated on: {new Date(selectedReport.scanDate).toLocaleDateString()}
              </Typography>
            </Box>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setSelectedReport(null)}>
            Close
          </Button>
          <Button variant="contained">
            Open Report
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Reports;