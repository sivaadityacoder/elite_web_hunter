import React, { useState } from 'react';
import {
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  Chip,
  List,
  ListItem,
  Avatar,
  useTheme,
  alpha,
} from '@mui/material';
import {
  Security,
  CheckCircle,
  Timeline,
  BugReport,
  Shield,
  Speed,
} from '@mui/icons-material';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

const Dashboard: React.FC = () => {
  const theme = useTheme();
  const [stats] = useState({
    totalScans: 142,
    vulnerabilitiesFound: 1337,
    criticalIssues: 89,
    hostsScanned: 2847,
    lastScanTime: '2 hours ago',
    activeScans: 3,
  });

  const [recentScans] = useState([
    { id: 1, target: 'testphp.vulnweb.com', status: 'completed', vulnerabilities: 6, severity: 'high', time: '1 hour ago' },
    { id: 2, target: 'acet.ac.in', status: 'completed', vulnerabilities: 12, severity: 'critical', time: '3 hours ago' },
    { id: 3, target: 'university.edu', status: 'running', vulnerabilities: 0, severity: 'unknown', time: 'In progress' },
    { id: 4, target: 'company.com', status: 'completed', vulnerabilities: 24, severity: 'critical', time: '6 hours ago' },
  ]);

  const vulnerabilityData = [
    { name: 'Jan', vulnerabilities: 24 },
    { name: 'Feb', vulnerabilities: 31 },
    { name: 'Mar', vulnerabilities: 45 },
    { name: 'Apr', vulnerabilities: 38 },
    { name: 'May', vulnerabilities: 52 },
    { name: 'Jun', vulnerabilities: 61 },
  ];

  const severityData = [
    { name: 'Critical', value: 35, color: '#ff4444' },
    { name: 'High', value: 28, color: '#ff8800' },
    { name: 'Medium', value: 22, color: '#ffaa00' },
    { name: 'Low', value: 15, color: '#00e676' },
  ];

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return theme.palette.success.main;
      case 'running': return theme.palette.warning.main;
      case 'failed': return theme.palette.error.main;
      default: return theme.palette.grey[500];
    }
  };

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'critical': return theme.palette.error.main;
      case 'high': return '#ff8800';
      case 'medium': return theme.palette.warning.main;
      case 'low': return theme.palette.success.main;
      default: return theme.palette.grey[500];
    }
  };

  return (
    <Box sx={{ flexGrow: 1 }}>
      <Typography variant="h1" gutterBottom sx={{ mb: 4, textAlign: 'center' }}>
        Security Dashboard
      </Typography>

      {/* Stats Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ height: '100%' }}>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Avatar sx={{ bgcolor: theme.palette.primary.main, mr: 2 }}>
                  <Security />
                </Avatar>
                <Typography variant="h6">Total Scans</Typography>
              </Box>
              <Typography variant="h3" sx={{ color: theme.palette.primary.main }}>
                {stats.totalScans}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                +12% from last month
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ height: '100%' }}>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Avatar sx={{ bgcolor: theme.palette.error.main, mr: 2 }}>
                  <BugReport />
                </Avatar>
                <Typography variant="h6">Vulnerabilities</Typography>
              </Box>
              <Typography variant="h3" sx={{ color: theme.palette.error.main }}>
                {stats.vulnerabilitiesFound}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                {stats.criticalIssues} critical issues
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ height: '100%' }}>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Avatar sx={{ bgcolor: theme.palette.warning.main, mr: 2 }}>
                  <Shield />
                </Avatar>
                <Typography variant="h6">Hosts Scanned</Typography>
              </Box>
              <Typography variant="h3" sx={{ color: theme.palette.warning.main }}>
                {stats.hostsScanned}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Last scan: {stats.lastScanTime}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ height: '100%' }}>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Avatar sx={{ bgcolor: theme.palette.info.main, mr: 2 }}>
                  <Speed />
                </Avatar>
                <Typography variant="h6">Active Scans</Typography>
              </Box>
              <Typography variant="h3" sx={{ color: theme.palette.info.main }}>
                {stats.activeScans}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Currently running
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Charts */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h2" gutterBottom>
                Vulnerability Trends
              </Typography>
              <Box sx={{ height: 300 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={vulnerabilityData}>
                    <CartesianGrid strokeDasharray="3 3" stroke={alpha(theme.palette.primary.main, 0.2)} />
                    <XAxis dataKey="name" stroke={theme.palette.text.primary} />
                    <YAxis stroke={theme.palette.text.primary} />
                    <Tooltip 
                      contentStyle={{ 
                        backgroundColor: theme.palette.background.paper,
                        border: `1px solid ${theme.palette.primary.main}`,
                        borderRadius: '8px',
                      }}
                    />
                    <Line 
                      type="monotone" 
                      dataKey="vulnerabilities" 
                      stroke={theme.palette.primary.main} 
                      strokeWidth={3}
                      dot={{ fill: theme.palette.primary.main, strokeWidth: 2, r: 6 }}
                    />
                  </LineChart>
                </ResponsiveContainer>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h2" gutterBottom>
                Severity Distribution
              </Typography>
              <Box sx={{ height: 300 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={severityData}
                      cx="50%"
                      cy="50%"
                      outerRadius={80}
                      dataKey="value"
                      label={(entry: any) => `${entry.name} ${(entry.percent * 100).toFixed(0)}%`}
                    >
                      {severityData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Recent Scans */}
      <Card>
        <CardContent>
          <Typography variant="h2" gutterBottom>
            Recent Security Scans
          </Typography>
          <List>
            {recentScans.map((scan) => (
              <ListItem key={scan.id} sx={{ mb: 1 }}>
                <Paper
                  sx={{
                    width: '100%',
                    p: 2,
                    background: alpha(theme.palette.background.paper, 0.8),
                    border: `1px solid ${alpha(theme.palette.primary.main, 0.2)}`,
                  }}
                >
                  <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                    <Box sx={{ display: 'flex', alignItems: 'center' }}>
                      <Avatar sx={{ bgcolor: getStatusColor(scan.status), mr: 2 }}>
                        {scan.status === 'completed' ? <CheckCircle /> : 
                         scan.status === 'running' ? <Timeline /> : <Error />}
                      </Avatar>
                      <Box>
                        <Typography variant="h6">{scan.target}</Typography>
                        <Typography variant="body2" color="text.secondary">
                          {scan.time}
                        </Typography>
                      </Box>
                    </Box>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                      <Chip
                        label={`${scan.vulnerabilities} vulnerabilities`}
                        color={scan.vulnerabilities > 10 ? 'error' : 'warning'}
                        size="small"
                      />
                      <Chip
                        label={scan.severity}
                        sx={{ 
                          bgcolor: getSeverityColor(scan.severity),
                          color: '#fff',
                        }}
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
    </Box>
  );
};

export default Dashboard;