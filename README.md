# 🛡️ LogScan IPS

**LogScan IPS** is a lightweight, real-time Intrusion Prevention System (IPS) designed to monitor web server logs, detect malicious patterns (SQLi, XSS, Path Traversal), and automatically block attacking IP addresses via a simulated firewall.

Features a premium, dark-themed **Real-Time Security Dashboard** to visualize threats as they happen.

![Dashboard Preview](portal.png)

## 🚀 Features

- **Real-Time Log Monitoring**: Uses a non-blocking `tail -f` style generator to watch logs with zero CPU waste.
- **Signature-Based Detection**: Advanced Regex patterns to catch:
  - **SQL Injection (SQLi)**: `UNION SELECT`, `OR '1'='1'`, etc.
  - **Cross-Site Scripting (XSS)**: `<script>`, `onerror`, `onload` payloads.
  - **Directory Traversal**: `../../etc/passwd`, `%2e%2e%2f` patterns.
- **Active Firewall Simulation**: Automatically blacklists offending IPs and drops future requests.
- **Interactive Dashboard**: Modern, cyber-themed UI built with FastAPI and Vanilla JS.
- **Automated Reporting**: Logs hits to `alerts.csv` for forensic auditing.

## 🛠️ Technology Stack

- **Backend**: Python 3.12, FastAPI, Uvicorn
- **Frontend**: Vanilla HTML5/CSS3 (Glassmorphism), JavaScript (Short Polling)
- **Security**: Regex-based Signature Analysis, HTML Content Escaping

## 📥 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/logscan-ips.git
   cd logscan-ips
   ```

2. **Set up a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # Mac/Linux
   # .venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

### 1. Start the Detection Engine
In one terminal, run the main monitor:
```bash
python3 main.py
```

### 2. Launch the Dashboard
In a second terminal, start the API server:
```bash
python3 -m uvicorn api:app --reload
```
Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

### 3. Simulating an Attack
To test the detection, append a malicious line to the log file:
```bash
echo '1.2.3.4 - - [05/Feb/2026:14:10:00] "GET /?id=1 UNION SELECT" 200 512' >> access.log
```
The dashboard will update instantly, showing the threat and the newly blocked IP.

## 📂 Project Structure

- `main.py`: Core entry point and monitoring loop.
- `monitor.py`: Real-time file following logic.
- `detector.py`: Security signatures and threat analysis.
- `parser.py`: Regex logic for log parsing.
- `firewall.py`: Active blocking and blacklist management.
- `reporter.py`: CSV logging utilities.
- `api.py`: FastAPI endpoints for the dashboard.
- `static/index.html`: Premium Frontend UI.

## ⚖️ License
This project is open-source and available under the MIT License.

---
*Created as part of a Cybersecurity Log Analytics exploration.*
