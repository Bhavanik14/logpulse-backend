from celery import Celery
import requests
from app.config import settings
from app.parser import parse_raw_logs, analyze_log_dataframe

# Initialize Celery with Redis as the Message Broker
celery_app = Celery(
    "logpulse_workers",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

@celery_app.task(name="tasks.process_large_log_file")
def process_large_log_file(log_lines: list) -> dict:
    """
    Background worker task to parse heavy text logs, compute 
    metrics via Pandas, and dispatch system alerts if anomalies are found.
    """
    print("⏳ [Worker] Initializing asynchronous log processing pipeline...")
    
    # 1. Extract structured data using Regex
    parsed_logs = parse_raw_logs(log_lines)
    
    # 2. Run data processing via Pandas
    analytics_result = analyze_log_dataframe(parsed_logs)
    
    # 3. Threat Detection: Check for malicious traffic anomalies
    if analytics_result.get("critical_anomalies"):
        dispatch_security_alert(analytics_result)
        
    print("✅ [Worker] Background pipeline processing finished successfully.")
    return analytics_result

def dispatch_security_alert(metrics: dict):
    """
    Dispatches instant webhook alerts to external production channels (e.g., Discord).
    """
    payload = {
        "content": f"🚨 **LogPulse Security Alert!** Anomaly detected.\n"
                   f"- **Total Logs Scanned:** {metrics['total_logs']}\n"
                   f"- **Error Rate:** {metrics['error_rate_percentage']}%\n"
                   f"- **Suspicious Flagged IPs:** {', '.join(metrics['critical_anomalies'])}"
    }
    try:
        # Mock request to target integration channels
        requests.post(settings.DISCORD_WEBHOOK_URL, json=payload, timeout=5)
        print("🔔 [Alert Engine] Instant security incident report dispatched.")
    except Exception as e:
        print(f"⚠️ [Alert Engine] Webhook update failed: {e}")
