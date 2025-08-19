import React, { useState } from 'react';
import { 
  ThemeProvider, 
  CssBaseline, 
  AppBar, 
  Toolbar, 
  Typography, 
  Container, 
  Box,
  Tabs,
  Tab,
  IconButton,
  Tooltip,
  Fade
} from '@mui/material';
import { 
  Upload, 
  Dashboard, 
  Code as CodeIcon,
  GitHub as GitHubIcon,
  Help as HelpIcon 
} from '@mui/icons-material';
import theme from './theme';
import ConversionPage from './components/ConversionPage';
import DashboardPage from './components/DashboardPage';
import './App.css';

function TabPanel({ children, value, index, ...other }) {
  return (
    <div
      role="tabpanel"
      hidden={value !== index}
      id={`tabpanel-${index}`}
      aria-labelledby={`tab-${index}`}
      {...other}
    >
      {value === index && (
        <Fade in={true} timeout={300}>
          <Box sx={{ py: 3 }}>
            {children}
          </Box>
        </Fade>
      )}
    </div>
  );
}

function App() {
  const [tabValue, setTabValue] = useState(0);

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Box sx={{ flexGrow: 1, minHeight: '100vh', backgroundColor: 'background.default' }}>
        {/* App Bar */}
        <AppBar position="static" elevation={1}>
          <Toolbar>
            <CodeIcon sx={{ mr: 2 }} />
            <Typography variant="h6" component="div" sx={{ flexGrow: 1, fontWeight: 600 }}>
              Test Converter
            </Typography>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <Tooltip title="Help & Documentation">
                <IconButton color="inherit">
                  <HelpIcon />
                </IconButton>
              </Tooltip>
              <Tooltip title="View on GitHub">
                <IconButton color="inherit">
                  <GitHubIcon />
                </IconButton>
              </Tooltip>
            </Box>
          </Toolbar>
        </AppBar>

        {/* Navigation Tabs */}
        <Box sx={{ borderBottom: 1, borderColor: 'divider', backgroundColor: 'background.paper' }}>
          <Container maxWidth="lg">
            <Tabs
              value={tabValue}
              onChange={handleTabChange}
              aria-label="navigation tabs"
              sx={{
                '& .MuiTab-root': {
                  textTransform: 'none',
                  fontWeight: 500,
                  fontSize: '1rem',
                  minHeight: 64,
                },
              }}
            >
              <Tab
                icon={<Upload />}
                iconPosition="start"
                label="Convert Code"
                id="tab-0"
                aria-controls="tabpanel-0"
              />
              <Tab
                icon={<Dashboard />}
                iconPosition="start"
                label="Dashboard"
                id="tab-1"
                aria-controls="tabpanel-1"
              />
            </Tabs>
          </Container>
        </Box>

        {/* Main Content */}
        <Container maxWidth="lg" sx={{ minHeight: 'calc(100vh - 128px)' }}>
          <TabPanel value={tabValue} index={0}>
            <ConversionPage />
          </TabPanel>
          <TabPanel value={tabValue} index={1}>
            <DashboardPage />
          </TabPanel>
        </Container>

        {/* Footer */}
        <Box
          component="footer"
          sx={{
            py: 3,
            px: 2,
            mt: 'auto',
            backgroundColor: 'background.paper',
            borderTop: '1px solid',
            borderColor: 'divider',
          }}
        >
          <Container maxWidth="lg">
            <Typography variant="body2" color="text.secondary" align="center">
              © 2024 Selenium to Playwright Converter. Built with React, Material-UI, and Flask.
            </Typography>
          </Container>
        </Box>
      </Box>
    </ThemeProvider>
  );
}

export default App;

