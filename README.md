# Port-Scanner
A Python script that scans common network ports on a target (localhost) to check whether they are open or closed.

## What it does
- Scans common ports: 21 (FTP) , 22 (SSH), 23 (Telnet), 80(HTTP), 443(HTTPS), 3306(MySql), 8080 (HTTP alt)
- uses Python's socket module to attempt connections
- Reports OPEN or CLOSED status for each port

## How to run
1. Install Python 3
2. Run: Python Port Scanner.py
3. View the scan result in terminal.

## What I learned
This projecct helped me understood TCP connections, sockets, and how port  scanning  works as a basic reconnaissance technique used in cybersecurity (only tested my Local host) 
