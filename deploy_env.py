import os
import subprocess
import time
import re
import socket
import sys

# We need requests to get public IP
try:
    import requests
except ImportError:
    print("Installing requests library...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
    import requests

def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('localhost', port)) == 0

def get_public_ip():
    try:
        return requests.get("https://api.ipify.org", timeout=5).text.strip()
    except Exception as e:
        print(f"Warning: Could not fetch public IP address: {e}")
        return "Unknown"

def main():
    print("--- Starting ResumeIQ Deployment & localtunnel ---")
    
    # 1. Start Streamlit if not already running on port 8501
    port = 8501
    if is_port_in_use(port):
        print(f"Port {port} is already in use. Assuming Streamlit is running.")
    else:
        print(f"Starting Streamlit app in the background on port {port}...")
        # Start streamlit in background and redirect outputs to logs
        streamlit_log = open("streamlit.log", "w")
        subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app.py", "--browser.gatherUsageStats", "false"],
            stdout=streamlit_log,
            stderr=streamlit_log,
            text=True
        )
        # Give it a moment to boot
        time.sleep(3)
        
    # 2. Get Public IP (needed for localtunnel password)
    public_ip = get_public_ip()
    print(f"Public IP (Localtunnel password): {public_ip}")
    
    # 3. Check if localtunnel is already running by checking processes
    # We can check if a process with 'npx localtunnel' or 'localtunnel' is active
    try:
        proc_check = subprocess.check_output(["pgrep", "-f", "localtunnel"])
        lt_running = True
    except (subprocess.CalledProcessError, FileNotFoundError):
        lt_running = False
        
    if lt_running:
        print("localtunnel process is already running.")
        # Try to read the last URL from localtunnel.log if available
        url = None
        if os.path.exists("localtunnel.log"):
            with open("localtunnel.log", "r") as f:
                content = f.read()
                matches = re.findall(r'your url is:\s*(https?://\S+)', content, re.I)
                if matches:
                    url = matches[-1]
    else:
        print("Starting localtunnel...")
        lt_log = open("localtunnel.log", "w")
        lt_proc = subprocess.Popen(
            ["npx", "localtunnel", "--port", str(port)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        
        # Read localtunnel stdout to extract URL
        url = None
        start_time = time.time()
        print("Waiting for localtunnel public URL...")
        while time.time() - start_time < 30:
            line = lt_proc.stdout.readline()
            if not line:
                time.sleep(0.5)
                continue
            print(f"lt: {line.strip()}")
            lt_log.write(line)
            lt_log.flush()
            
            # Check for URL pattern
            match = re.search(r'your url is:\s*(https?://\S+)', line, re.I)
            if match:
                url = match.group(1)
                break
                
    if not url:
        print("Error: Failed to obtain public URL from localtunnel.")
        return
        
    print(f"\n🎉 Public URL: {url}")
    print(f"🔑 Password/IP for localtunnel landing page: {public_ip}\n")
    
    # Write dotenv variable for GitLab CI/CD runner to use
    shared_env_path = "/Users/sai/resumeiq_deploy.env"
    with open(shared_env_path, "w") as f:
        f.write(f"DYNAMIC_ENVIRONMENT_URL={url}\n")
    print(f"Shared dotenv file written to {shared_env_path}")
    
    # Write deployment info to local file
    with open("DEPLOYMENT_INFO.txt", "w") as f:
        f.write(f"URL: {url}\n")
        f.write(f"IP: {public_ip}\n")
        f.write(f"Timestamp: {time.asctime()}\n")

if __name__ == "__main__":
    main()
