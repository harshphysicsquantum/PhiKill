Phikill – CLI Phishing Detection Tool
Phikill is a command-line based phishing detection system that analyzes unstructured text to identify potential social engineering attacks. It uses a layered, rule-driven approach to detect suspicious patterns commonly found in phishing messages.
Features
Fast CLI-based analysis
Rule-based detection engine

Detects multiple phishing indicators:

Urgency creation (e.g., “act now”, “limited time”)
Financial/reward lures
Credential harvesting attempts
Payment requests
Account verification threats
Structured output with detected risk indicators

Installation
git clone 
cd phikill

(Optional: create virtual environment)

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
Usage
python phikill.py "Your input text here"
Example:
python phikill.py "Your account will be suspended! Click here to verify now."
Sample Output
[!] Phishing Indicators Detected:
- Urgency Trigger
- Account Verification Threat

Risk Level: HIGH
How It Works
Phikill performs static text analysis using predefined rules to identify phishing patterns. It scans input text for linguistic and contextual cues associated with social engineering attacks.
Each detection layer focuses on a specific category:
Urgency detection
Financial/reward bait
Credential requests
Payment solicitation
Account-related threats
The system aggregates these signals to produce a final risk assessment.

Future Improvements
Machine Learning-based classification
Email/file input support
API integration
Web-based interface
Real-world phishing dataset testing

Contributing
Contributions are welcome. Feel free to open issues or submit pull requests.
