import React from 'react';
import {
  Box,
  Paper,
  Typography,
  IconButton,
  Tooltip
} from '@mui/material';
import { ContentCopy } from '@mui/icons-material';

const CodeDisplay = ({ code, title = "Converted Playwright TypeScript Code" }) => {
  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(code);
    } catch (err) {
      console.error('Failed to copy code:', err);
    }
  };

  return (
    <Paper sx={{ mb: 3 }}>
      <Box 
        display="flex" 
        justifyContent="space-between" 
        alignItems="center" 
        p={2} 
        borderBottom={1} 
        borderColor="divider"
      >
        <Typography variant="h6">{title}</Typography>
        <Tooltip title="Copy to clipboard">
          <IconButton onClick={handleCopy} size="small">
            <ContentCopy />
          </IconButton>
        </Tooltip>
      </Box>
      <Box
        component="pre"
        sx={{
          p: 2,
          m: 0,
          backgroundColor: '#f5f5f5',
          fontFamily: 'Monaco, Menlo, "Ubuntu Mono", monospace',
          fontSize: '14px',
          lineHeight: 1.5,
          overflow: 'auto',
          maxHeight: '500px',
          whiteSpace: 'pre-wrap',
          wordBreak: 'break-word'
        }}
      >
        <code>{code}</code>
      </Box>
    </Paper>
  );
};

export default CodeDisplay;

