import React, { useState } from 'react';
import {
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  TextField,
  Button,
  Switch,
  FormControlLabel,
  Alert,
  useTheme,
} from '@mui/material';
import {
  Settings as SettingsIcon,
  Security,
  Notifications,
  Storage,
  Save,
} from '@mui/icons-material';

const Settings: React.FC = () => {
  const theme = useTheme();
  const [settings, setSettings] = useState({
    api: {
      endpoint: 'http://localhost:8000',
      timeout: 30,
    },
    scanning: {
      enableGoogleDorking: true,
      enableCVEChecking: true,
      enableOWASPTesting: true,
      maxConcurrentScans: 3,
    },
    notifications: {
      enableEmailNotifications: false,
      enableDesktopNotifications: true,
      emailAddress: '',
    },
    reports: {
      autoGeneratePDF: true,
      includeExecutiveSummary: true,
      retentionDays: 30,
    },
  });

  const handleSave = () => {
    // Save settings logic here
    console.log('Saving settings:', settings);
  };

  return (
    <Box sx={{ flexGrow: 1 }}>
      <Typography variant="h1" gutterBottom sx={{ mb: 4, textAlign: 'center' }}>
        Settings
      </Typography>

      <Grid container spacing={3}>
        {/* API Settings */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <SettingsIcon sx={{ mr: 2, color: theme.palette.primary.main }} />
                <Typography variant="h2">API Configuration</Typography>
              </Box>
              
              <TextField
                fullWidth
                label="API Endpoint"
                value={settings.api.endpoint}
                onChange={(e) => setSettings(prev => ({
                  ...prev,
                  api: { ...prev.api, endpoint: e.target.value }
                }))}
                sx={{ mb: 2 }}
              />
              
              <TextField
                fullWidth
                label="Request Timeout (seconds)"
                type="number"
                value={settings.api.timeout}
                onChange={(e) => setSettings(prev => ({
                  ...prev,
                  api: { ...prev.api, timeout: parseInt(e.target.value) }
                }))}
              />
            </CardContent>
          </Card>
        </Grid>

        {/* Scanning Settings */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Security sx={{ mr: 2, color: theme.palette.primary.main }} />
                <Typography variant="h2">Scanning Options</Typography>
              </Box>
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.scanning.enableGoogleDorking}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      scanning: { ...prev.scanning, enableGoogleDorking: e.target.checked }
                    }))}
                  />
                }
                label="Enable Google Dorking"
                sx={{ mb: 1 }}
              />
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.scanning.enableCVEChecking}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      scanning: { ...prev.scanning, enableCVEChecking: e.target.checked }
                    }))}
                  />
                }
                label="Enable CVE Checking"
                sx={{ mb: 1 }}
              />
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.scanning.enableOWASPTesting}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      scanning: { ...prev.scanning, enableOWASPTesting: e.target.checked }
                    }))}
                  />
                }
                label="Enable OWASP Testing"
                sx={{ mb: 2 }}
              />
              
              <TextField
                fullWidth
                label="Max Concurrent Scans"
                type="number"
                value={settings.scanning.maxConcurrentScans}
                onChange={(e) => setSettings(prev => ({
                  ...prev,
                  scanning: { ...prev.scanning, maxConcurrentScans: parseInt(e.target.value) }
                }))}
              />
            </CardContent>
          </Card>
        </Grid>

        {/* Notification Settings */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Notifications sx={{ mr: 2, color: theme.palette.primary.main }} />
                <Typography variant="h2">Notifications</Typography>
              </Box>
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.notifications.enableEmailNotifications}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      notifications: { ...prev.notifications, enableEmailNotifications: e.target.checked }
                    }))}
                  />
                }
                label="Email Notifications"
                sx={{ mb: 1 }}
              />
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.notifications.enableDesktopNotifications}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      notifications: { ...prev.notifications, enableDesktopNotifications: e.target.checked }
                    }))}
                  />
                }
                label="Desktop Notifications"
                sx={{ mb: 2 }}
              />
              
              {settings.notifications.enableEmailNotifications && (
                <TextField
                  fullWidth
                  label="Email Address"
                  type="email"
                  value={settings.notifications.emailAddress}
                  onChange={(e) => setSettings(prev => ({
                    ...prev,
                    notifications: { ...prev.notifications, emailAddress: e.target.value }
                  }))}
                />
              )}
            </CardContent>
          </Card>
        </Grid>

        {/* Report Settings */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                <Storage sx={{ mr: 2, color: theme.palette.primary.main }} />
                <Typography variant="h2">Report Settings</Typography>
              </Box>
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.reports.autoGeneratePDF}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      reports: { ...prev.reports, autoGeneratePDF: e.target.checked }
                    }))}
                  />
                }
                label="Auto-generate PDF Reports"
                sx={{ mb: 1 }}
              />
              
              <FormControlLabel
                control={
                  <Switch
                    checked={settings.reports.includeExecutiveSummary}
                    onChange={(e) => setSettings(prev => ({
                      ...prev,
                      reports: { ...prev.reports, includeExecutiveSummary: e.target.checked }
                    }))}
                  />
                }
                label="Include Executive Summary"
                sx={{ mb: 2 }}
              />
              
              <TextField
                fullWidth
                label="Report Retention (days)"
                type="number"
                value={settings.reports.retentionDays}
                onChange={(e) => setSettings(prev => ({
                  ...prev,
                  reports: { ...prev.reports, retentionDays: parseInt(e.target.value) }
                }))}
              />
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Box sx={{ mt: 4, textAlign: 'center' }}>
        <Button
          variant="contained"
          size="large"
          onClick={handleSave}
          startIcon={<SettingsIcon />}
          sx={{ minWidth: 200 }}
        >
          Save Settings
        </Button>
      </Box>

      <Alert severity="info" sx={{ mt: 3 }}>
        Changes will take effect after the next scan or application restart.
      </Alert>
    </Box>
  );
};

export default Settings;