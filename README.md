# infra-automation
Python-based script for infrastructure provisioning and service configuration
This script helps with creating vitual machines in the AWS cloud and configuring them from scratch.
The tool allows users to define machines dynamically.
It will run a Bash script to install and configure a basic service (like NGINX)
Log all errors and important info in a log file
                                    
Requirements:
- Python 3.8 or newer
- Bash (for running the shell script on Windows, use Git Bash or WSL)

Run this command before running the script:
python3 -m venv venv

Run this command to activate the virtual environment:
source venv/bin/activate

Run this command to install dependencies:
pip install -r requirements.txt

Script name / location:
src/input_handler.py