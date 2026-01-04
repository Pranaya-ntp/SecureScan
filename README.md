# 🔍 SecureScan - Automated Penetration Testing Framework

An educational automated penetration testing tool designed to identify common web application vulnerabilities and security misconfigurations.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-Educational-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

---

## 🎯 Project Overview

SecureScan is a comprehensive security scanning framework that automates the detection of common vulnerabilities in web applications and network services. Built with Python, it provides an all-in-one solution for security assessment and penetration testing.

### 🌟 Key Features

- **Port Scanning** - Identifies open ports and running services
- **SQL Injection Detection** - Tests for SQL injection vulnerabilities in forms and URL parameters
- **XSS Testing** - Detects Cross-Site Scripting vulnerabilities
- **Security Headers Analysis** - Checks for missing security headers
- **Directory Traversal Testing** - Identifies path traversal vulnerabilities
- **Weak Authentication Detection** - Tests for common/default credentials
- **Risk Assessment** - Calculates overall security risk score
- **Automated Reporting** - Generates detailed reports in TXT and JSON formats

---

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.8 or higher
pip (Python package manager)
```

### Installation

```bash
# Clone the repository
git clone https://github.com/Pranaya-ntp/SecureScan.git
cd SecureScan

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run the scanner
python securescan.py

# Follow the prompts:
# 1. Enter target hostname (e.g., localhost)
# 2. Does target have web application? (y/n)
# 3. Enter URL if applicable (e.g., http://localhost:5000)
```

---

## 📋 Modules

### 1️⃣ Port Scanner
Scans specified port ranges to identify open ports and detect running services.

```python
scanner.port_scan(port_range=(1, 1024))
```

**Detects:**
- Open ports
- Service identification (HTTP, SSH, MySQL, etc.)
- Network exposure

---

### 2️⃣ SQL Injection Tester
Tests for SQL injection vulnerabilities in forms and URL parameters.

**Test Payloads:**
- `' OR '1'='1`
- `admin' --`
- `' UNION SELECT NULL--`

**Identifies:**
- SQL syntax errors in responses
- Successful injection attempts
- Vulnerable input fields

---

### 3️⃣ XSS (Cross-Site Scripting) Tester
Detects reflected and stored XSS vulnerabilities.

**Test Payloads:**
- `<script>alert('XSS')</script>`
- `<img src=x onerror=alert('XSS')>`
- `<svg/onload=alert('XSS')>`

**Checks for:**
- Unescaped user input
- JavaScript execution
- HTML injection

---

### 4️⃣ Security Headers Checker
Analyzes HTTP security headers to identify missing protections.

**Checks for:**
- ❌ X-Frame-Options (Clickjacking protection)
- ❌ X-Content-Type-Options (MIME sniffing prevention)
- ❌ X-XSS-Protection (XSS filter)
- ❌ Strict-Transport-Security (HTTPS enforcement)
- ❌ Content-Security-Policy (Resource loading control)
- ⚠️ Server version disclosure

---

### 5️⃣ Directory Traversal Tester
Tests for path traversal vulnerabilities.

**Test Payloads:**
- `../../../etc/passwd`
- `..\..\..\..\windows\win.ini`
- `....//....//etc/passwd`

---

### 6️⃣ Weak Authentication Tester
Tests login forms with common credential combinations.

**Tests Against:**
- admin/admin
- admin/password
- root/root
- test/test
- guest/guest

---

## 📊 Sample Output

```
======================================================================
  ____                           ____                  
 / ___|  ___  ___ _   _ _ __ ___/ ___|  ___ __ _ _ __  
 \___ \ / _ \/ __| | | | '__/ _ \___ \ / __/ _` | '_ \ 
  ___) |  __/ (__| |_| | | |  __/___) | (_| (_| | | | |
 |____/ \___|\___|\__,_|_|  \___|____/ \___\__,_|_| |_|

        Automated Penetration Testing Framework v1.0
======================================================================

[*] Starting Port Scan...
[+] Port 80 OPEN - HTTP
[+] Port 443 OPEN - HTTPS

[*] Testing for SQL Injection...
[!] VULNERABLE - SQL Injection found!
    Payload: ' OR '1'='1

[*] Testing for XSS...
[!] XSS Vulnerability found!
    Payload: <script>alert('XSS')</script>

[*] Checking Security Headers...
[!] Missing: X-Frame-Options
[!] Missing: Content-Security-Policy

======================================================================
RISK ASSESSMENT:
Risk Score: 39
Risk Level: CRITICAL
======================================================================

[+] Report saved: reports/scan_report_20260104_111939.txt
[✓] Scan Complete!
```

---

## 📁 Project Structure

```
SecureScan/
├── securescan.py          # Main scanner application
├── vulnerable_app.py      # Test vulnerable application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── reports/              # Generated scan reports
│   ├── scan_report_*.txt
│   └── scan_report_*.json
└── screenshots/          # Demo screenshots
```

---

## 📝 Generated Reports

SecureScan generates comprehensive reports in two formats:

### Text Report (`.txt`)
- Executive summary
- Open ports listing
- Detailed vulnerability descriptions
- Risk assessment
- Remediation recommendations

### JSON Report (`.json`)
- Machine-readable format
- Structured vulnerability data
- Integration-ready output
- Automated processing support

---

## 🎓 Educational Use Cases

### 1. Security Training
- Learn about common web vulnerabilities
- Understand attack methodologies
- Practice defensive security

### 2. Penetration Testing Practice
- Authorized security assessments
- Vulnerability assessment workflows
- Report generation practice

### 3. Secure Development
- Test your own applications
- Identify security flaws early
- Implement security best practices

---

## ⚠️ Legal Disclaimer

**IMPORTANT: READ CAREFULLY**

This tool is designed for **EDUCATIONAL PURPOSES ONLY** and **AUTHORIZED SECURITY TESTING**.

### ✅ Permitted Use:
- Testing your own applications
- Authorized penetration testing with written permission
- Educational and research purposes
- Security training and demonstrations

### ❌ Prohibited Use:
- Testing systems without explicit authorization
- Unauthorized access to computer systems
- Malicious activities of any kind
- Violating any local, state, or federal laws

**By using this tool, you agree:**
- To obtain proper authorization before testing any system
- To comply with all applicable laws and regulations
- That the developers assume NO LIABILITY for misuse
- To use this tool responsibly and ethically

**Unauthorized access to computer systems is ILLEGAL and may result in criminal prosecution.**

---

## 🛡️ Security Best Practices

When using SecureScan:

1. **Always get written permission** before scanning any system
2. **Test in controlled environments** (local VMs, authorized test sites)
3. **Document your activities** for legal protection
4. **Respect rate limits** to avoid DoS conditions
5. **Report findings responsibly** through proper channels

---

## 🔧 Configuration

### Port Range
Modify the port scanning range in the code:
```python
scanner.port_scan(port_range=(1, 65535))  # Scan all ports
```

### Timeout Settings
Adjust request timeouts:
```python
response = requests.get(url, timeout=10)  # 10 second timeout
```

### Custom Payloads
Add your own test payloads in the respective modules.

---

## 📚 Dependencies

```txt
requests>=2.31.0       # HTTP library
beautifulsoup4>=4.12.0 # HTML parsing
lxml>=4.9.0           # XML/HTML processing
```

Install all dependencies:
```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

This is an educational project. Contributions are welcome!

### How to Contribute:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/NewModule`)
3. Commit your changes (`git commit -m 'Add new security module'`)
4. Push to branch (`git push origin feature/NewModule`)
5. Open a Pull Request

### Contribution Ideas:
- Add new vulnerability detection modules
- Improve existing detection algorithms
- Enhance report formatting
- Add support for additional protocols
- Improve documentation

---

## 🐛 Known Limitations

- Port scanning limited to TCP ports
- False positives possible in vulnerability detection
- Requires target to be accessible via network
- No support for authenticated scans (yet)
- Limited to HTTP/HTTPS protocols

---

## 🔮 Future Enhancements

- [ ] Authentication support for protected resources
- [ ] Subdomain enumeration
- [ ] SSL/TLS configuration testing
- [ ] API security testing
- [ ] WordPress/CMS specific checks
- [ ] Multi-threading for faster scans
- [ ] HTML report generation
- [ ] Integration with vulnerability databases (CVE)
- [ ] Custom scan profiles
- [ ] Proxy support

---

## 📖 Learning Resources

### Recommended Reading:
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Web Security Academy](https://portswigger.net/web-security)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

### Practice Platforms:
- [DVWA](http://www.dvwa.co.uk/) - Damn Vulnerable Web Application
- [WebGoat](https://owasp.org/www-project-webgoat/) - OWASP Training Platform
- [HackTheBox](https://www.hackthebox.eu/) - Penetration Testing Labs

---

## 📊 Vulnerability Severity Levels

| Severity | Description | Risk Score |
|----------|-------------|------------|
| 🔴 CRITICAL | Immediate exploitation possible, severe impact | 10 |
| 🟠 HIGH | Easy to exploit, significant impact | 7 |
| 🟡 MEDIUM | Moderate difficulty, moderate impact | 4 |
| 🟢 LOW | Difficult to exploit, minimal impact | 2 |

---

## 🎯 Risk Assessment

Risk levels are calculated based on cumulative severity scores:

- **CRITICAL** (30+): Immediate action required
- **HIGH** (20-29): Priority remediation
- **MEDIUM** (10-19): Schedule fixes soon
- **LOW** (<10): Address during maintenance

---

## 💡 Tips for Effective Scanning

1. **Start with port scanning** to identify attack surface
2. **Test individual modules** before full scan
3. **Review reports carefully** - not all findings are exploitable
4. **Verify findings manually** to reduce false positives
5. **Compare scans over time** to track security improvements

---

## 🏆 Use Cases Demonstrated

This project demonstrates:
- ✅ Python programming proficiency
- ✅ Network security knowledge
- ✅ Web application security expertise
- ✅ Penetration testing methodology
- ✅ Automation and scripting skills
- ✅ Security best practices
- ✅ Professional documentation

---

## 📧 Contact & Support

**Project Author:** Pranaya  
**GitHub:** [@Pranaya-ntp](https://github.com/Pranaya-ntp)

For questions, suggestions, or security concerns, please open an issue on GitHub.

---

## 📄 License

This project is released for **educational purposes only**. 

**MIT License** - See LICENSE file for details.

---

## 🙏 Acknowledgments

- Inspired by industry-standard pentesting tools
- Built for cybersecurity education
- Thanks to the open-source security community

---

## ⭐ Show Your Support

If this project helped you learn about web security, please:
- ⭐ Star this repository
- 🍴 Fork for your own learning
- 🐛 Report issues you find
- 💡 Suggest improvements

---

**Remember: With great power comes great responsibility. Use your knowledge ethically! 🛡️**
