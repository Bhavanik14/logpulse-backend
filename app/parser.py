import re
import pandas as pd
from typing import List, Dict, Any

# Standard Nginx/Apache Combined Log Format Regex Pattern
LOG_PATTERN = r'(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) - - \[(?P<timestamp>[^\]]+)\] "(?P<method>\w+) (?P<path>[^\s]+) [^"]+" (?P<status>\d{3}) (?P<size>\d+)'

def parse_raw_logs(log_lines: List[str]) -> List[Dict[str, Any]]:
    """
    Extracts structured data from raw log strings using Regular Expressions.
    """
    parsed_data = []
    compiled_regex = re.compile(LOG_PATTERN)
    
    for line in log_lines:
        match = compiled_regex.match(line)
        if match:
            data = match.groupdict()
            data['status'] = int(data['status'])
            data['size'] = int(data['size'])
            parsed_data.append(data)
            
    return parsed_data

def analyze_log_dataframe(parsed_logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Uses Pandas to process logs, calculate error rates, and flag anomalies.
    """
    if not parsed_logs:
        return {"total_logs": 0, "error_count": 0, "error_rate_percentage": 0.0, "critical_anomalies": []}
        
    df = pd.DataFrame(parsed_logs)
    
    # Identify server errors (5xx status codes)
    server_errors = df[df['status'] >= 500]
    
    # Calculate the error rate percentage
    total_count = len(df)
    error_count = len(server_errors)
    error_rate = (error_count / total_count) * 100 if total_count > 0 else 0.0
    
    # Flag critical anomalies if a single IP generates more than 10 server errors
    if not server_errors.empty:
        ip_error_counts = server_errors['ip'].value_counts()
        suspicious_ips = ip_error_counts[ip_error_counts > 10].index.tolist()
    else:
        suspicious_ips = []
    
    return {
        "total_logs": total_count,
        "error_count": error_count,
        "error_rate_percentage": round(error_rate, 2),
        "critical_anomalies": suspicious_ips
    }
