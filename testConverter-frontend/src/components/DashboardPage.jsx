import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Chip,
  CircularProgress,
  Alert,
  LinearProgress
} from '@mui/material';
import {
  TrendingUp,
  CheckCircle,
  Error,
  Code,
  Timer,
  Storage
} from '@mui/icons-material';

const DashboardPage = () => {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:5000/api/dashboard');
      const data = await response.json();
      setDashboardData(data);
    } catch (err) {
      setError('Failed to load dashboard data: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString();
  };

  const formatFileSize = (bytes) => {
    if (!bytes) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  const getStatusChip = (status) => {
    switch (status) {
      case 'success':
        return <Chip label="Success" color="success" size="small" icon={<CheckCircle />} />;
      case 'failed':
        return <Chip label="Failed" color="error" size="small" icon={<Error />} />;
      case 'in_progress':
        return <Chip label="In Progress" color="warning" size="small" />;
      default:
        return <Chip label={status} size="small" />;
    }
  };

  const getLanguageChip = (language) => {
    const colors = {
      java: 'primary',
      python: 'secondary',
      zip: 'default'
    };
    return <Chip label={language.toUpperCase()} color={colors[language] || 'default'} size="small" />;
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Alert severity="error" sx={{ mb: 3 }}>
        {error}
      </Alert>
    );
  }

  const stats = dashboardData?.statistics || {};
  const conversions = dashboardData?.recent_conversions || [];

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Conversion Dashboard
      </Typography>
      <Typography variant="body1" color="text.secondary" paragraph>
        Overview of your Selenium to Playwright conversions and statistics.
      </Typography>

      {/* Statistics Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Total Conversions
                  </Typography>
                  <Typography variant="h4">
                    {stats.total_conversions || 0}
                  </Typography>
                </Box>
                <TrendingUp color="primary" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Successful
                  </Typography>
                  <Typography variant="h4" color="success.main">
                    {stats.successful_conversions || 0}
                  </Typography>
                </Box>
                <CheckCircle color="success" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Failed
                  </Typography>
                  <Typography variant="h4" color="error.main">
                    {stats.failed_conversions || 0}
                  </Typography>
                </Box>
                <Error color="error" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Success Rate
                  </Typography>
                  <Typography variant="h4" color="primary.main">
                    {stats.success_rate?.toFixed(1) || 0}%
                  </Typography>
                </Box>
                <Box sx={{ width: 40, height: 40 }}>
                  <CircularProgress
                    variant="determinate"
                    value={stats.success_rate || 0}
                    size={40}
                    thickness={4}
                  />
                </Box>
              </Box>
              <LinearProgress
                variant="determinate"
                value={stats.success_rate || 0}
                sx={{ mt: 1 }}
              />
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Recent Conversions Table */}
      <Card>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            Recent Conversions
          </Typography>
          <TableContainer>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>Original File</TableCell>
                  <TableCell>Language</TableCell>
                  <TableCell>Status</TableCell>
                  <TableCell>Lines</TableCell>
                  <TableCell>Size</TableCell>
                  <TableCell>Time</TableCell>
                  <TableCell>Date</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {conversions.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={7} align="center">
                      <Typography color="text.secondary">
                        No conversions yet. Upload a file to get started!
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  conversions.map((conversion) => (
                    <TableRow key={conversion.id}>
                      <TableCell>
                        <Typography variant="body2" fontWeight="medium">
                          {conversion.original_filename}
                        </Typography>
                        {conversion.converted_filename && (
                          <Typography variant="caption" color="text.secondary">
                            → {conversion.converted_filename}
                          </Typography>
                        )}
                      </TableCell>
                      <TableCell>
                        {getLanguageChip(conversion.source_language)}
                      </TableCell>
                      <TableCell>
                        {getStatusChip(conversion.status)}
                        {conversion.error_message && (
                          <Typography variant="caption" color="error" display="block">
                            {conversion.error_message}
                          </Typography>
                        )}
                      </TableCell>
                      <TableCell>
                        <Box display="flex" alignItems="center" gap={0.5}>
                          <Code fontSize="small" color="action" />
                          {conversion.lines_converted || '-'}
                        </Box>
                      </TableCell>
                      <TableCell>
                        <Box display="flex" alignItems="center" gap={0.5}>
                          <Storage fontSize="small" color="action" />
                          {formatFileSize(conversion.file_size)}
                        </Box>
                      </TableCell>
                      <TableCell>
                        <Box display="flex" alignItems="center" gap={0.5}>
                          <Timer fontSize="small" color="action" />
                          {conversion.conversion_time ? 
                            `${conversion.conversion_time.toFixed(2)}s` : '-'}
                        </Box>
                      </TableCell>
                      <TableCell>
                        <Typography variant="body2">
                          {formatDate(conversion.created_at)}
                        </Typography>
                      </TableCell>
                    </TableRow>
                  ))
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
};

export default DashboardPage;

