# Port-Scanner
A Python script that scans common network ports on a target (localhost) to check whether they are open or closed.

## What it does
- Scans common ports: 21 (FTP) , 22 (SSH), 23 (Telnet), 80(HTTP), 443(HTTPS), 3306(MySql), 8080 (HTTP alt)
- uses Python's socket module to attempt connections
- Reports OPEN or CLOSED status for each port

## Testing 
Initially tested against localhost (127.0.0.1) during development. To verify the 
scanner works correctly against a real external target, I also ran it against 
scanme.nmap.org (45.33.32.156) — Nmap's official public server set up specifically 
for legal scanning practice.

## RESULT
Port 22 (SSH) and Port 80 (HTTP) were detected as open, which matches 
the expected configuration of the test server — confirming the scanner correctly 
identifies real open/closed ports, not just local ones.


## How to run
1. Install Python 3
2. Run: Python Port Scanner.py
3. View the scan result in terminal.

## What I learned
This projecct helped me understood TCP connections, sockets, and how port  scanning  works as a basic reconnaissance technique used in cybersecurity (only tested my Local host and nmap.org.in)

## Ethical note

All scans performed either on localhost (127.0.0.1) or on 
scanme.nmap.org — Nmap's official public server provided 
specifically for legal scanning practice.
