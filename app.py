from flask import Flask, jsonify
from flask_cors import CORS
import subprocess
import platform

app = Flask(__name__)
CORS(app) # Permite que o dashboard acesse a API

def run_command(command):
    try:
        output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, timeout=10)
        return output.decode('utf-8')
    except Exception as e:
        return str(e)

@app.route('/api/health', methods=['GET'])
def get_health():
    # Ping (Google DNS)
    ping_cmd = "ping -c 4 8.8.8.8"
    
    # DNS Lookup
    dns_cmd = "nslookup google.com"
    
    # Traceroute (Limitado a 5 saltos para ser rápido)
    trace_cmd = "traceroute -m 5 8.8.8.8"

    results = {
        "ping": run_command(ping_cmd),
        "dns": run_command(dns_cmd),
        "traceroute": run_command(trace_cmd)
    }
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)