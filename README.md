# Network Config Parser

A simple Python tool that parses Cisco-style show running-config outputs and extracts:
  - Hostname
  - Interfaces (IP, mask, status)
  - Static Routes
  - Access Lists
The extracted information is saved as a structured JSON file for easier use in automation, audits, or documentation.

  Project structure:
.
├── parser.py          # Main script
├── router1.txt        # Sample input (show running-config)
└── config.json        # Sample output (parsed JSON)

Usage :

1. Prepare Input
On a Cisco device, run:
show running-config
Copy the output and save it to a file, e.g. router1.txt.
2. Run the Parser
python3 parser.py -i router1.txt -o config.json
3. Example Output
 - Parsing complete! Output saved to config.json


# Setup Guide

1. Clone the Repository
```
git clone https://github.com/<your-username>/network-config-parser.git
cd network-config-parser
```
2. Create Virtual Environment (recommended)
```
python3 -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows
```


3. Install Dependencies
  ```
  pip install -r requirements.txt
  Run the Tool
  python3 parser.py -i router1.txt -o config.json
  ```


