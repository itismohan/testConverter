import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import {
  Box,
  Paper,
  Typography,
  Button,
  CircularProgress,
  Alert,
  Chip,
  Grid,
  Card,
  CardContent,
  IconButton,
  Snackbar,
  Divider
} from '@mui/material';
import {
  CloudUpload,
  Download,
  ContentCopy,
  CheckCircle,
  Error,
  Code,
  Timer,
  Storage
} from '@mui/icons-material';
import CodeDisplay from './CodeDisplay';

const ConversionPage = () => {
  const [file, setFile] = useState(null);
  const [converting, setConverting] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [snackbar, setSnackbar] = useState({ open: false, message: '', severity: 'success' });

  const onDrop = useCallback((acceptedFiles) => {
    const uploadedFile = acceptedFiles[0];
    if (uploadedFile) {
      setFile(uploadedFile);
      setResult(null);
      setError(null);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'text/x-java-source': ['.java'],
      'text/x-python': ['.py'],
      'application/zip': ['.zip']
    },
    maxSize: 1000 * 1024 * 1024, // 1000MB
    multiple: false
  });

  const handleConvert = async () => {
    if (!file) return;

    setConverting(true);
    setError(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://localhost:5000/api/convert', {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();

      if (data.success) {
        setResult(data);
        setSnackbar({
          open: true,
          message: 'Conversion completed successfully!',
          severity: 'success'
        });
      } else {
        setError(data.error || 'Conversion failed');
      }
    } catch (err) {
      setError('Network error: ' + err.message);
    } finally {
      setConverting(false);
    }
  };

  const handleDownload = () => {
    if (result?.download_url) {
      window.open(result.download_url, '_blank');
    }
  };

  const handleCopy = async () => {
    if (result?.converted_code) {
      try {
        await navigator.clipboard.writeText(result.converted_code);
        setSnackbar({
          open: true,
          message: 'Code copied to clipboard!',
          severity: 'success'
        });
      } catch (err) {
        setSnackbar({
          open: true,
          message: 'Failed to copy code',
          severity: 'error'
        });
      }
    }
  };

  const getFileTypeChip = (filename) => {
    if (filename.endsWith('.java')) {
      return <Chip label="Java" color="primary" size="small" />;
    } else if (filename.endsWith('.py')) {
      return <Chip label="Python" color="secondary" size="small" />;
    } else if (filename.endsWith('.zip')) {
      return <Chip label="ZIP Archive" color="default" size="small" />;
    }
    return null;
  };

  const formatFileSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Convert Code to Playwright TypeScript
      </Typography>
      <Typography variant="body1" color="text.secondary" paragraph>
        Upload your Selenium Java or Python files, or a ZIP archive containing your test suite.
        The converter will transform your code to Playwright TypeScript format.
      </Typography>

      {/* File Upload Area */}
      <Paper
        {...getRootProps()}
        sx={{
          p: 4,
          mb: 3,
          border: '2px dashed',
          borderColor: isDragActive ? 'primary.main' : 'grey.300',
          backgroundColor: isDragActive ? 'action.hover' : 'background.paper',
          cursor: 'pointer',
          textAlign: 'center',
          transition: 'all 0.3s ease',
          '&:hover': {
            borderColor: 'primary.main',
            backgroundColor: 'action.hover',
          }
        }}
      >
        <input {...getInputProps()} />
        <CloudUpload sx={{ fontSize: 48, color: 'primary.main', mb: 2 }} />
        <Typography variant="h6" gutterBottom>
          {isDragActive ? 'Drop the file here' : 'Drag & drop a file here, or click to select'}
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Supports .java, .py, and .zip files (up to 1000MB)
        </Typography>
      </Paper>

      {/* Selected File Info */}
      {file && (
        <Card sx={{ mb: 3 }}>
          <CardContent>
            <Grid container spacing={2} alignItems="center">
              <Grid item xs={12} sm={6}>
                <Box display="flex" alignItems="center" gap={1}>
                  <Typography variant="h6">{file.name}</Typography>
                  {getFileTypeChip(file.name)}
                </Box>
                <Typography variant="body2" color="text.secondary">
                  Size: {formatFileSize(file.size)}
                </Typography>
              </Grid>
              <Grid item xs={12} sm={6}>
                <Box display="flex" justifyContent="flex-end" gap={1}>
                  <Button
                    variant="contained"
                    onClick={handleConvert}
                    disabled={converting}
                    startIcon={converting ? <CircularProgress size={20} /> : <Code />}
                  >
                    {converting ? 'Converting...' : 'Convert to Playwright'}
                  </Button>
                </Box>
              </Grid>
            </Grid>
          </CardContent>
        </Card>
      )}

      {/* Error Display */}
      {error && (
        <Alert severity="error" sx={{ mb: 3 }} icon={<Error />}>
          {error}
        </Alert>
      )}

      {/* Conversion Result */}
      {result && (
        <Box>
          <Card sx={{ mb: 3 }}>
            <CardContent>
              <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                <Typography variant="h6" display="flex" alignItems="center" gap={1}>
                  <CheckCircle color="success" />
                  Conversion Successful
                </Typography>
                <Box display="flex" gap={1}>
                  <Button
                    variant="outlined"
                    startIcon={<ContentCopy />}
                    onClick={handleCopy}
                  >
                    Copy Code
                  </Button>
                  <Button
                    variant="contained"
                    startIcon={<Download />}
                    onClick={handleDownload}
                  >
                    Download
                  </Button>
                </Box>
              </Box>
              
              <Divider sx={{ mb: 2 }} />
              
              {/* Conversion Statistics */}
              <Grid container spacing={2} sx={{ mb: 2 }}>
                <Grid item xs={12} sm={4}>
                  <Box display="flex" alignItems="center" gap={1}>
                    <Code color="primary" />
                    <Typography variant="body2">
                      Lines: {result.stats?.lines_converted || 0}
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} sm={4}>
                  <Box display="flex" alignItems="center" gap={1}>
                    <Timer color="primary" />
                    <Typography variant="body2">
                      Time: {result.stats?.conversion_time?.toFixed(2) || 0}s
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} sm={4}>
                  <Box display="flex" alignItems="center" gap={1}>
                    <Storage color="primary" />
                    <Typography variant="body2">
                      Size: {formatFileSize(result.stats?.file_size || 0)}
                    </Typography>
                  </Box>
                </Grid>
              </Grid>
            </CardContent>
          </Card>

          {/* Code Display */}
          <CodeDisplay code={result.converted_code} />
        </Box>
      )}

      {/* Snackbar for notifications */}
      <Snackbar
        open={snackbar.open}
        autoHideDuration={4000}
        onClose={() => setSnackbar({ ...snackbar, open: false })}
      >
        <Alert 
          onClose={() => setSnackbar({ ...snackbar, open: false })} 
          severity={snackbar.severity}
        >
          {snackbar.message}
        </Alert>
      </Snackbar>
    </Box>
  );
};

export default ConversionPage;

