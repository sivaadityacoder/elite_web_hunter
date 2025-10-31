import React, { useState } from 'react';
import { Routes, Route, useNavigate } from 'react-router-dom';
import {
  AppBar,
  Toolbar,
  Typography,
  Container,
  Box,
  Drawer,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  ListItemButton,
  Divider,
  IconButton,
  useTheme,
  alpha,
} from '@mui/material';
import {
  Security,
  Dashboard,
  Scanner,
  Assessment,
  Report,
  Settings,
  Menu as MenuIcon,
  Shield,
} from '@mui/icons-material';

// Import pages
import DashboardPage from './pages/Dashboard';
import ScannerPage from './pages/Scanner';
import ReportsPage from './pages/Reports';
import SettingsPage from './pages/Settings';

const drawerWidth = 280;

const App: React.FC = () => {
  const theme = useTheme();
  const navigate = useNavigate();
  const [drawerOpen, setDrawerOpen] = useState(false);

  const menuItems = [
    { text: 'Dashboard', icon: <Dashboard />, path: '/' },
    { text: 'Security Scanner', icon: <Scanner />, path: '/scanner' },
    { text: 'Vulnerability Assessment', icon: <Assessment />, path: '/assessment' },
    { text: 'Reports', icon: <Report />, path: '/reports' },
    { text: 'Settings', icon: <Settings />, path: '/settings' },
  ];

  const handleDrawerToggle = () => {
    setDrawerOpen(!drawerOpen);
  };

  const handleNavigation = (path: string) => {
    navigate(path);
    setDrawerOpen(false);
  };

  return (
    <Box sx={{ display: 'flex' }}>
      {/* App Bar */}
      <AppBar
        position="fixed"
        sx={{
          width: { sm: `calc(100% - ${drawerWidth}px)` },
          ml: { sm: `${drawerWidth}px` },
          background: 'linear-gradient(135deg, #000000 0%, #1a1a1a 100%)',
          backdropFilter: 'blur(20px)',
          borderBottom: `1px solid ${alpha(theme.palette.primary.main, 0.2)}`,
        }}
      >
        <Toolbar>
          <IconButton
            color="inherit"
            aria-label="open drawer"
            edge="start"
            onClick={handleDrawerToggle}
            sx={{ mr: 2, display: { sm: 'none' } }}
          >
            <MenuIcon />
          </IconButton>
          <Shield sx={{ mr: 2, color: theme.palette.primary.main }} />
          <Typography variant="h6" noWrap component="div" sx={{ flexGrow: 1 }}>
            Elite Web Hunter v3.0
          </Typography>
          <Typography variant="body2" sx={{ color: theme.palette.primary.main }}>
            Professional Security Framework
          </Typography>
        </Toolbar>
      </AppBar>

      {/* Navigation Drawer */}
      <Box
        component="nav"
        sx={{ width: { sm: drawerWidth }, flexShrink: { sm: 0 } }}
      >
        <Drawer
          variant="temporary"
          open={drawerOpen}
          onClose={handleDrawerToggle}
          ModalProps={{ keepMounted: true }}
          sx={{
            display: { xs: 'block', sm: 'none' },
            '& .MuiDrawer-paper': {
              boxSizing: 'border-box',
              width: drawerWidth,
              background: 'linear-gradient(180deg, #000000 0%, #1a1a1a 100%)',
              borderRight: `1px solid ${alpha(theme.palette.primary.main, 0.2)}`,
            },
          }}
        >
          <DrawerContent menuItems={menuItems} onNavigate={handleNavigation} />
        </Drawer>
        <Drawer
          variant="permanent"
          sx={{
            display: { xs: 'none', sm: 'block' },
            '& .MuiDrawer-paper': {
              boxSizing: 'border-box',
              width: drawerWidth,
              background: 'linear-gradient(180deg, #000000 0%, #1a1a1a 100%)',
              borderRight: `1px solid ${alpha(theme.palette.primary.main, 0.2)}`,
            },
          }}
          open
        >
          <DrawerContent menuItems={menuItems} onNavigate={handleNavigation} />
        </Drawer>
      </Box>

      {/* Main Content */}
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
          width: { sm: `calc(100% - ${drawerWidth}px)` },
          minHeight: '100vh',
          background: 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)',
        }}
      >
        <Toolbar />
        <Container maxWidth="xl">
          <Routes>
            <Route path="/" element={<DashboardPage />} />
            <Route path="/scanner" element={<ScannerPage />} />
            <Route path="/assessment" element={<ScannerPage />} />
            <Route path="/reports" element={<ReportsPage />} />
            <Route path="/settings" element={<SettingsPage />} />
          </Routes>
        </Container>
      </Box>
    </Box>
  );
};

// Drawer Content Component
interface DrawerContentProps {
  menuItems: Array<{ text: string; icon: React.ReactNode; path: string }>;
  onNavigate: (path: string) => void;
}

const DrawerContent: React.FC<DrawerContentProps> = ({ menuItems, onNavigate }) => {
  const theme = useTheme();

  return (
    <div>
      <Toolbar sx={{ 
        background: 'linear-gradient(135deg, #00e676 0%, #00c853 100%)',
        color: '#000000',
        justifyContent: 'center',
        alignItems: 'center',
      }}>
        <Security sx={{ mr: 1 }} />
        <Typography variant="h6" sx={{ fontWeight: 700 }}>
          ELITE HUNTER
        </Typography>
      </Toolbar>
      <Divider sx={{ borderColor: alpha(theme.palette.primary.main, 0.2) }} />
      <List>
        {menuItems.map((item) => (
          <ListItem key={item.text} disablePadding>
            <ListItemButton
              onClick={() => onNavigate(item.path)}
              sx={{
                py: 1.5,
                px: 3,
                '&:hover': {
                  backgroundColor: alpha(theme.palette.primary.main, 0.1),
                  borderLeft: `3px solid ${theme.palette.primary.main}`,
                },
              }}
            >
              <ListItemIcon sx={{ color: theme.palette.primary.main }}>
                {item.icon}
              </ListItemIcon>
              <ListItemText 
                primary={item.text}
                sx={{ 
                  '& .MuiListItemText-primary': {
                    fontSize: '0.95rem',
                    fontWeight: 500,
                  }
                }}
              />
            </ListItemButton>
          </ListItem>
        ))}
      </List>
    </div>
  );
};

export default App;