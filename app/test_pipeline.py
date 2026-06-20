import json
from app.parser import parse_raw_logs, analyze_log_dataframe

def run_local_test():
    print("🚀 Loading sample log file...")
    try:
        with open("sample_server.log", "r") as file:
            log_lines = file.readlines()
    except FileNotFoundError:
        print("❌ Error: sample_server.log file not found in root directory!")
        return

    print("⚙️ Parsing raw text strings using regex...")
    parsed_data = parse_raw_logs(log_lines)
    
    print("📊 Processing metrics inside Pandas...")
    analytics_result = analyze_log_dataframe(parsed_data)
    
    print("\n✅ Data Processing Complete! Results:")
    print(json.dumps(analytics_result, indent=4))

if __name__ == "__main__":
    run_local_test()
