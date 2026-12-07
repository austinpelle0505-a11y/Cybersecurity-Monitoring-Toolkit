\# Cybersecurity Monitoring Toolkit



\## Project Information

\- Author: Augustine Onyango

\- Course: CYB 333 - Security Automation

\- Project: Final Project

\- Programming Language: Python

\- Development Environment: Anaconda

\- Operating System: Windows



\## Project Overview



The Cybersecurity Monitoring Toolkit is a Python-based application designed to automate common cybersecurity monitoring and assessment tasks. The project demonstrates how automation can improve security monitoring, identify potential threats, and reduce manual effort.



The toolkit integrates three independent security modules into a centralized, interactive command-line application.



\## Features



\### 1. File Integrity Monitor

\- Generates SHA-256 file hashes.

\- Compares original and current file hashes.

\- Detects file content modifications.

\- Displays security alerts and timestamps.

\- Handles missing file errors.



\### 2. Failed Login Analyzer

\- Analyzes authentication log files.

\- Identifies failed login attempts.

\- Counts failed attempts by source IP address.

\- Flags IP addresses that meet the alert threshold.

\- Generates analysis summaries and timestamps.

\- Handles missing log file errors.



\### 3. Password Strength Checker

\- Evaluates password length and complexity.

\- Identifies selected commonly used passwords.

\- Classifies passwords as Weak, Moderate, or Strong.

\- Provides security recommendations.

\- Uses hidden password input.

\- Rejects empty password submissions.



\### 4. Main Menu

\- Provides centralized access to all three modules.

\- Supports interactive menu selections.

\- Includes input validation and error handling.

\- Allows users to exit the application safely.



\## Project Files



| File | Description |

| --- | --- |

| main.py | Central application menu |

| file\_integrity.py | File integrity monitoring module |

| failed\_login\_analyzer.py | Authentication log analysis module |

| password\_checker.py | Password strength evaluation module |

| sample\_file.txt | Sample file for integrity testing |

| sample\_auth.log | Simulated authentication log |

| README.md | Project documentation |



\## Requirements



\- Python 3

\- Windows Command Prompt or Anaconda Prompt

\- Basic command-line knowledge



The project uses Python standard libraries and does not require external packages or API keys.



The application was developed and tested using Python 3.14.6.



\## Installation and Usage



1\. Download or clone this GitHub repository.

2\. Open Command Prompt or Anaconda Prompt.

3\. Navigate to the project directory.

4\. Run the following command:



&#x20;   python main.py



5\. Select one of the available menu options:



&#x20;   \[1] File Integrity Monitor

&#x20;   \[2] Failed Login Analyzer

&#x20;   \[3] Password Strength Checker

&#x20;   \[4] Exit Application



\## Testing



\### File Integrity Monitor

Use sample\_file.txt to test file integrity. Compare the file without making changes, then repeat the test after modifying its contents.



\### Failed Login Analyzer

Use sample\_auth.log to analyze simulated failed login attempts. The alert threshold is three failed attempts per source IP address.



\### Password Strength Checker

Enter fictional passwords to evaluate weak, moderate, and strong classifications. Submit an empty password to test input validation.



\## Security Best Practices



\- SHA-256 hashing for file integrity verification.

\- Hidden password entry.

\- Input validation and exception handling.

\- Timestamped security results.

\- Modular and reusable Python code.

\- Use of simulated authentication data.

\- No hardcoded API keys or personal credentials.



\## AI Assistance



ChatGPT was used to assist with project planning, Python code generation, code explanations, troubleshooting, testing procedures, and documentation.



The generated scripts were executed and tested in the local development environment.



\## Limitations



This toolkit is intended for educational purposes.



The file integrity module performs on-demand checks rather than continuous monitoring. The login analyzer uses threshold-based detection, which may produce false positives. The password checker uses a basic scoring system and does not guarantee password security or check breached-password databases.



\## Future Enhancements



\- Continuous file integrity monitoring.

\- Automated email security alerts.

\- Configurable failed login thresholds.

\- Expanded authentication log support.

\- Security dashboard and report generation.

\- Integration with SIEM platforms.



\## Disclaimer



This project is intended for educational and authorized cybersecurity activities only. Users should only analyze files, logs, and systems they own or have permission to access.

