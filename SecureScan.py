"""
SecureScan - Automated Penetration Testing Framework
Educational Purpose Only - Authorized Use Only
"""

import socket
import requests
from urllib.parse import urljoin, urlparse
import re
import hashlib
import threading
import time
from datetime import datetime
import json
import os
from bs4 import BeautifulSoup
import warnings
warnings.filterwarnings('ignore')

class Colors:
    """Color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

class SecureScan:
    def __init__(self, target):
        self.target = target
        self.results = {
            'target': target,
            'scan_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'vulnerabilities': [],
            'open_ports': [],
            'services': [],
            'risk_score': 0
        }
        
    def banner(self):
        """Display tool banner"""
        print(f"{Colors.CYAN}")
        print("=" * 70)
        print("""
  ____                           ____                  
 / ___|  ___  ___ _   _ _ __ ___/ ___|  ___ __ _ _ __  
 \___ \ / _ \/ __| | | | '__/ _ \___ \ / __/ _` | '_ \ 
  ___) |  __/ (__| |_| | | |  __/___) | (_| (_| | | | |
 |____/ \___|\___|\__,_|_|  \___|____/ \___\__,_|_| |_|
                                                        
        Automated Penetration Testing Framework v1.0
        """)
        print("=" * 70)
        print(f"{Colors.WARNING}⚠️  EDUCATIONAL PURPOSE ONLY - AUTHORIZED USE ONLY ⚠️{Colors.END}")
        print("=" * 70)
        print(f"{Colors.END}\n")

    # ==================== MODULE 1: PORT SCANNING ====================
    
    def port_scan(self, port_range=(1, 1024)):
        """Scan for open ports"""
        print(f"\n{Colors.HEADER}[*] Starting Port Scan...{Colors.END}")
        print(f"[*] Target: {self.target}")
        print(f"[*] Port Range: {port_range[0]}-{port_range[1]}")
        
        open_ports = []
        
        try:
            target_ip = socket.gethostbyname(self.target)
            print(f"[*] Resolved IP: {target_ip}\n")
        except socket.gaierror:
            print(f"{Colors.FAIL}[!] Could not resolve hostname{Colors.END}")
            return []
        
        for port in range(port_range[0], port_range[1] + 1):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((target_ip, port))
            
            if result == 0:
                service = self.detect_service(port)
                open_ports.append({'port': port, 'service': service, 'state': 'open'})
                print(f"{Colors.GREEN}[+] Port {port} OPEN - {service}{Colors.END}")
            
            sock.close()
        
        self.results['open_ports'] = open_ports
        print(f"\n[*] Found {len(open_ports)} open ports")
        return open_ports
    
    def detect_service(self, port):
        """Detect service running on port"""
        common_ports = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP',
            53: 'DNS', 80: 'HTTP', 110: 'POP3', 143: 'IMAP',
            443: 'HTTPS', 445: 'SMB', 3306: 'MySQL', 3389: 'RDP',
            5432: 'PostgreSQL', 5900: 'VNC', 8080: 'HTTP-Proxy',
            8443: 'HTTPS-Alt', 27017: 'MongoDB'
        }
        return common_ports.get(port, 'Unknown')
    
    # ==================== MODULE 2: SQL INJECTION TESTING ====================
    
    def sql_injection_test(self, url):
        """Test for SQL injection vulnerabilities"""
        print(f"\n{Colors.HEADER}[*] Testing for SQL Injection...{Colors.END}")
        
        sql_payloads = [
            "' OR '1'='1",
            "' OR '1'='1' --",
            "' OR '1'='1' /*",
            "admin' --",
            "admin' #",
            "' UNION SELECT NULL--",
            "1' AND '1'='1",
            "1' AND '1'='2"
        ]
        
        vulnerabilities = []
        
        # Test URL parameters
        parsed_url = urlparse(url)
        if '?' in url:
            for payload in sql_payloads:
                test_url = url.replace('=', f'={payload}')
                try:
                    response = requests.get(test_url, timeout=5, verify=False)
                    
                    # Check for SQL error messages
                    error_patterns = [
                        r"SQL syntax.*MySQL",
                        r"Warning.*mysql_",
                        r"MySQLSyntaxErrorException",
                        r"PostgreSQL.*ERROR",
                        r"Driver.*SQL.*Server",
                        r"ORA-[0-9]+",
                        r"SQLite/JDBCDriver",
                        r"SQLite.Exception",
                        r"System.Data.SQLite.SQLiteException"
                    ]
                    
                    for pattern in error_patterns:
                        if re.search(pattern, response.text, re.IGNORECASE):
                            vuln = {
                                'type': 'SQL Injection',
                                'severity': 'CRITICAL',
                                'url': test_url,
                                'payload': payload,
                                'description': 'SQL error message detected in response'
                            }
                            vulnerabilities.append(vuln)
                            print(f"{Colors.FAIL}[!] VULNERABLE - SQL Injection found!{Colors.END}")
                            print(f"    Payload: {payload}")
                            break
                
                except requests.RequestException:
                    pass
        
        # Test forms
        vulnerabilities.extend(self.test_forms_for_sqli(url))
        
        self.results['vulnerabilities'].extend(vulnerabilities)
        
        if not vulnerabilities:
            print(f"{Colors.GREEN}[+] No SQL Injection vulnerabilities found{Colors.END}")
        
        return vulnerabilities
    
    def test_forms_for_sqli(self, url):
        """Test forms for SQL injection"""
        vulnerabilities = []
        
        try:
            response = requests.get(url, timeout=5, verify=False)
            soup = BeautifulSoup(response.content, 'html.parser')
            forms = soup.find_all('form')
            
            print(f"[*] Found {len(forms)} forms to test")
            
            for form in forms:
                action = form.get('action')
                method = form.get('method', 'get').lower()
                inputs = form.find_all('input')
                
                form_data = {}
                for input_tag in inputs:
                    input_name = input_tag.get('name')
                    input_type = input_tag.get('type', 'text')
                    
                    if input_name:
                        if input_type == 'text' or input_type == 'password':
                            form_data[input_name] = "' OR '1'='1"
                        else:
                            form_data[input_name] = 'test'
                
                if form_data:
                    target_url = urljoin(url, action) if action else url
                    
                    try:
                        if method == 'post':
                            test_response = requests.post(target_url, data=form_data, timeout=5, verify=False)
                        else:
                            test_response = requests.get(target_url, params=form_data, timeout=5, verify=False)
                        
                        if 'SQL' in test_response.text or 'sql' in test_response.text.lower():
                            vuln = {
                                'type': 'SQL Injection (Form)',
                                'severity': 'CRITICAL',
                                'url': target_url,
                                'method': method.upper(),
                                'description': 'Form appears vulnerable to SQL injection'
                            }
                            vulnerabilities.append(vuln)
                            print(f"{Colors.FAIL}[!] Form vulnerable to SQL Injection{Colors.END}")
                    
                    except requests.RequestException:
                        pass
        
        except requests.RequestException:
            pass
        
        return vulnerabilities
    
    # ==================== MODULE 3: XSS TESTING ====================
    
    def xss_test(self, url):
        """Test for Cross-Site Scripting vulnerabilities"""
        print(f"\n{Colors.HEADER}[*] Testing for XSS (Cross-Site Scripting)...{Colors.END}")
        
        xss_payloads = [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "<svg/onload=alert('XSS')>",
            "javascript:alert('XSS')",
            "<body onload=alert('XSS')>",
            "<iframe src=\"javascript:alert('XSS')\">",
            "<<SCRIPT>alert('XSS');//<</SCRIPT>",
            "<SCRIPT SRC=http://xss.test/xss.js></SCRIPT>"
        ]
        
        vulnerabilities = []
        
        try:
            response = requests.get(url, timeout=5, verify=False)
            soup = BeautifulSoup(response.content, 'html.parser')
            forms = soup.find_all('form')
            
            print(f"[*] Testing {len(forms)} forms for XSS")
            
            for form in forms:
                action = form.get('action')
                method = form.get('method', 'get').lower()
                inputs = form.find_all('input')
                
                for payload in xss_payloads:
                    form_data = {}
                    
                    for input_tag in inputs:
                        input_name = input_tag.get('name')
                        if input_name:
                            form_data[input_name] = payload
                    
                    if form_data:
                        target_url = urljoin(url, action) if action else url
                        
                        try:
                            if method == 'post':
                                test_response = requests.post(target_url, data=form_data, timeout=5, verify=False)
                            else:
                                test_response = requests.get(target_url, params=form_data, timeout=5, verify=False)
                            
                            # Check if payload is reflected in response
                            if payload in test_response.text:
                                vuln = {
                                    'type': 'Cross-Site Scripting (XSS)',
                                    'severity': 'HIGH',
                                    'url': target_url,
                                    'payload': payload,
                                    'description': 'XSS payload reflected in response without sanitization'
                                }
                                vulnerabilities.append(vuln)
                                print(f"{Colors.FAIL}[!] XSS Vulnerability found!{Colors.END}")
                                print(f"    Payload: {payload[:50]}...")
                                break
                        
                        except requests.RequestException:
                            pass
        
        except requests.RequestException:
            print(f"{Colors.WARNING}[!] Could not access URL{Colors.END}")
        
        self.results['vulnerabilities'].extend(vulnerabilities)
        
        if not vulnerabilities:
            print(f"{Colors.GREEN}[+] No XSS vulnerabilities found{Colors.END}")
        
        return vulnerabilities
    
    # ==================== MODULE 4: SECURITY HEADERS CHECK ====================
    
    def check_security_headers(self, url):
        """Check for security headers"""
        print(f"\n{Colors.HEADER}[*] Checking Security Headers...{Colors.END}")
        
        required_headers = {
            'X-Frame-Options': 'Protects against clickjacking',
            'X-Content-Type-Options': 'Prevents MIME sniffing',
            'X-XSS-Protection': 'Enables XSS filter',
            'Strict-Transport-Security': 'Enforces HTTPS',
            'Content-Security-Policy': 'Controls resource loading'
        }
        
        vulnerabilities = []
        
        try:
            response = requests.get(url, timeout=5, verify=False)
            headers = response.headers
            
            for header, description in required_headers.items():
                if header not in headers:
                    vuln = {
                        'type': 'Missing Security Header',
                        'severity': 'MEDIUM',
                        'header': header,
                        'description': f'Missing {header} - {description}'
                    }
                    vulnerabilities.append(vuln)
                    print(f"{Colors.WARNING}[!] Missing: {header}{Colors.END}")
                else:
                    print(f"{Colors.GREEN}[+] Found: {header} = {headers[header]}{Colors.END}")
            
            # Check for insecure headers
            if 'Server' in headers:
                print(f"{Colors.WARNING}[!] Server header exposes version: {headers['Server']}{Colors.END}")
                vuln = {
                    'type': 'Information Disclosure',
                    'severity': 'LOW',
                    'description': f'Server header reveals version information: {headers["Server"]}'
                }
                vulnerabilities.append(vuln)
        
        except requests.RequestException:
            print(f"{Colors.FAIL}[!] Could not check headers{Colors.END}")
        
        self.results['vulnerabilities'].extend(vulnerabilities)
        return vulnerabilities
    
    # ==================== MODULE 5: DIRECTORY TRAVERSAL ====================
    
    def directory_traversal_test(self, url):
        """Test for directory traversal vulnerabilities"""
        print(f"\n{Colors.HEADER}[*] Testing for Directory Traversal...{Colors.END}")
        
        payloads = [
            "../../../etc/passwd",
            "..\\..\\..\\windows\\win.ini",
            "....//....//....//etc/passwd",
            "..%2F..%2F..%2Fetc%2Fpasswd",
            "..%5c..%5c..%5cwindows%5cwin.ini"
        ]
        
        vulnerabilities = []
        
        # Test if URL has parameters
        if '?' in url:
            for payload in payloads:
                test_url = re.sub(r'=([^&]*)', f'={payload}', url)
                
                try:
                    response = requests.get(test_url, timeout=5, verify=False)
                    
                    # Check for common file contents
                    indicators = ['root:', '[extensions]', 'bin/bash']
                    
                    for indicator in indicators:
                        if indicator in response.text:
                            vuln = {
                                'type': 'Directory Traversal',
                                'severity': 'CRITICAL',
                                'url': test_url,
                                'payload': payload,
                                'description': 'Able to access system files'
                            }
                            vulnerabilities.append(vuln)
                            print(f"{Colors.FAIL}[!] Directory Traversal vulnerability found!{Colors.END}")
                            break
                
                except requests.RequestException:
                    pass
        
        self.results['vulnerabilities'].extend(vulnerabilities)
        
        if not vulnerabilities:
            print(f"{Colors.GREEN}[+] No Directory Traversal vulnerabilities found{Colors.END}")
        
        return vulnerabilities
    
    # ==================== MODULE 6: WEAK AUTHENTICATION ====================
    
    def test_weak_authentication(self, url):
        """Test for weak authentication"""
        print(f"\n{Colors.HEADER}[*] Testing for Weak Authentication...{Colors.END}")
        
        common_credentials = [
            ('admin', 'admin'),
            ('admin', 'password'),
            ('admin', '123456'),
            ('root', 'root'),
            ('root', 'toor'),
            ('administrator', 'administrator'),
            ('test', 'test'),
            ('guest', 'guest')
        ]
        
        vulnerabilities = []
        
        try:
            response = requests.get(url, timeout=5, verify=False)
            soup = BeautifulSoup(response.content, 'html.parser')
            forms = soup.find_all('form')
            
            for form in forms:
                # Look for login forms
                inputs = form.find_all('input')
                has_password = any(inp.get('type') == 'password' for inp in inputs)
                
                if has_password:
                    print(f"[*] Testing login form with common credentials")
                    
                    action = form.get('action')
                    method = form.get('method', 'get').lower()
                    target_url = urljoin(url, action) if action else url
                    
                    for username, password in common_credentials:
                        form_data = {}
                        
                        for input_tag in inputs:
                            input_name = input_tag.get('name')
                            input_type = input_tag.get('type', 'text')
                            
                            if input_name:
                                if input_type == 'password':
                                    form_data[input_name] = password
                                elif 'user' in input_name.lower() or 'email' in input_name.lower():
                                    form_data[input_name] = username
                                else:
                                    form_data[input_name] = 'test'
                        
                        try:
                            if method == 'post':
                                test_response = requests.post(target_url, data=form_data, timeout=5, verify=False, allow_redirects=True)
                            else:
                                test_response = requests.get(target_url, params=form_data, timeout=5, verify=False, allow_redirects=True)
                            
                            # Check if login was successful (various indicators)
                            success_indicators = ['welcome', 'dashboard', 'logout', 'profile', 'success']
                            fail_indicators = ['invalid', 'incorrect', 'failed', 'error', 'wrong']
                            
                            response_lower = test_response.text.lower()
                            
                            has_success = any(indicator in response_lower for indicator in success_indicators)
                            has_fail = any(indicator in response_lower for indicator in fail_indicators)
                            
                            if has_success and not has_fail:
                                vuln = {
                                    'type': 'Weak Authentication',
                                    'severity': 'CRITICAL',
                                    'url': target_url,
                                    'credentials': f'{username}:{password}',
                                    'description': 'Login successful with common credentials'
                                }
                                vulnerabilities.append(vuln)
                                print(f"{Colors.FAIL}[!] Weak credentials found: {username}:{password}{Colors.END}")
                                break
                        
                        except requests.RequestException:
                            pass
        
        except requests.RequestException:
            pass
        
        self.results['vulnerabilities'].extend(vulnerabilities)
        
        if not vulnerabilities:
            print(f"{Colors.GREEN}[+] No weak authentication found{Colors.END}")
        
        return vulnerabilities
    
    # ==================== RISK CALCULATION ====================
    
    def calculate_risk_score(self):
        """Calculate overall risk score"""
        severity_scores = {
            'CRITICAL': 10,
            'HIGH': 7,
            'MEDIUM': 4,
            'LOW': 2
        }
        
        total_score = 0
        for vuln in self.results['vulnerabilities']:
            total_score += severity_scores.get(vuln['severity'], 0)
        
        self.results['risk_score'] = total_score
        
        # Risk level
        if total_score >= 30:
            risk_level = 'CRITICAL'
            color = Colors.FAIL
        elif total_score >= 20:
            risk_level = 'HIGH'
            color = Colors.FAIL
        elif total_score >= 10:
            risk_level = 'MEDIUM'
            color = Colors.WARNING
        else:
            risk_level = 'LOW'
            color = Colors.GREEN
        
        self.results['risk_level'] = risk_level
        
        print(f"\n{Colors.HEADER}{'=' * 70}{Colors.END}")
        print(f"{Colors.BOLD}RISK ASSESSMENT:{Colors.END}")
        print(f"Risk Score: {color}{total_score}{Colors.END}")
        print(f"Risk Level: {color}{risk_level}{Colors.END}")
        print(f"{Colors.HEADER}{'=' * 70}{Colors.END}\n")
    
    # ==================== REPORT GENERATION ====================
    
    def generate_report(self):
        """Generate scan report"""
        print(f"\n{Colors.HEADER}[*] Generating Report...{Colors.END}")
        
        # Create reports directory
        if not os.path.exists('reports'):
            os.makedirs('reports')
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = f"reports/scan_report_{timestamp}.txt"
        json_file = f"reports/scan_report_{timestamp}.json"
        
        # Text Report
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("SECURESCAN - PENETRATION TESTING REPORT\n")
            f.write("=" * 70 + "\n\n")
            
            f.write(f"Target: {self.results['target']}\n")
            f.write(f"Scan Time: {self.results['scan_time']}\n")
            f.write(f"Risk Level: {self.results.get('risk_level', 'UNKNOWN')}\n")
            f.write(f"Risk Score: {self.results['risk_score']}\n\n")
            
            f.write("=" * 70 + "\n")
            f.write("OPEN PORTS\n")
            f.write("=" * 70 + "\n")
            
            if self.results['open_ports']:
                for port_info in self.results['open_ports']:
                    f.write(f"Port: {port_info['port']} | Service: {port_info['service']} | State: {port_info['state']}\n")
            else:
                f.write("No open ports found in scanned range\n")
            
            f.write("\n" + "=" * 70 + "\n")
            f.write("VULNERABILITIES\n")
            f.write("=" * 70 + "\n\n")
            
            if self.results['vulnerabilities']:
                for i, vuln in enumerate(self.results['vulnerabilities'], 1):
                    f.write(f"[{i}] {vuln['type']}\n")
                    f.write(f"    Severity: {vuln['severity']}\n")
                    f.write(f"    Description: {vuln['description']}\n")
                    if 'url' in vuln:
                        f.write(f"    URL: {vuln['url']}\n")
                    if 'payload' in vuln:
                        f.write(f"    Payload: {vuln['payload']}\n")
                    f.write("\n")
            else:
                f.write("No vulnerabilities found\n")
            
            f.write("\n" + "=" * 70 + "\n")
            f.write("RECOMMENDATIONS\n")
            f.write("=" * 70 + "\n")
            f.write("1. Fix all CRITICAL and HIGH severity vulnerabilities immediately\n")
            f.write("2. Implement security headers (CSP, X-Frame-Options, etc.)\n")
            f.write("3. Use parameterized queries to prevent SQL injection\n")
            f.write("4. Sanitize and validate all user inputs\n")
            f.write("5. Implement strong authentication mechanisms\n")
            f.write("6. Regular security assessments and updates\n")
            f.write("7. Security awareness training for developers\n")
        
        # JSON Report
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=4)
        
        print(f"{Colors.GREEN}[+] Text report saved: {report_file}{Colors.END}")
        print(f"{Colors.GREEN}[+] JSON report saved: {json_file}{Colors.END}")
    
    # ==================== FULL SCAN ====================
    
    def run_full_scan(self, url=None):
        """Run complete security scan"""
        self.banner()
        
        print(f"{Colors.BOLD}Starting comprehensive security scan...{Colors.END}\n")
        print(f"Target: {self.target}")
        
        if url:
            print(f"URL: {url}\n")
        
        # Module 1: Port Scanning
        self.port_scan(port_range=(1, 100))  # Scan first 100 ports for demo
        
        if url:
            # Module 2: SQL Injection
            self.sql_injection_test(url)
            
            # Module 3: XSS
            self.xss_test(url)
            
            # Module 4: Security Headers
            self.check_security_headers(url)
            
            # Module 5: Directory Traversal
            self.directory_traversal_test(url)
            
            # Module 6: Weak Authentication
            self.test_weak_authentication(url)
        
        # Calculate Risk
        self.calculate_risk_score()
        
        # Generate Report
        self.generate_report()
        
        print(f"\n{Colors.GREEN}{Colors.BOLD}[✓] Scan Complete!{Colors.END}\n")


# ==================== MAIN EXECUTION ====================

if __name__ == "__main__":
    print(f"{Colors.CYAN}")
    print("=" * 70)
    print("SecureScan - Automated Penetration Testing Framework")
    print("=" * 70)
    print(f"{Colors.END}")
    
    print(f"\n{Colors.WARNING}⚠️  LEGAL DISCLAIMER:{Colors.END}")
    print("This tool is for EDUCATIONAL and AUTHORIZED TESTING ONLY.")
    print("Unauthorized use is ILLEGAL. Always get written permission.")
    print("The developers assume NO LIABILITY for misuse.\n")
    
    # Example usage
    target = input(f"{Colors.BOLD}Enter target hostname (e.g., localhost): {Colors.END}").strip()
    
    if not target:
        target = "localhost"
    
    has_web = input(f"{Colors.BOLD}Does target have a web application? (y/n): {Colors.END}").lower().strip()
    
    url = None
    if has_web == 'y':
        url = input(f"{Colors.BOLD}Enter URL (e.g., http://localhost:5000): {Colors.END}").strip()
        if not url:
            url = "http://localhost:5000"
    
    # Run scan
    scanner = SecureScan(target)
    scanner.run_full_scan(url)
    
    print(f"\n{Colors.GREEN}Thank you for using SecureScan!{Colors.END}")
    print(f"{Colors.CYAN}Check the 'reports' folder for detailed results.{Colors.END}\n")