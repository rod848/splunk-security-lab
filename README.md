# Security Log Analysis with Splunk 🛡️

## Project Overview
This project simulates a **Brute Force SSH Attack** scenario to demonstrate security monitoring capabilities using **Splunk Enterprise**. 

I developed a Python script to generate realistic server logs (`linux_secure` format) containing both legitimate traffic and malicious authentication attempts. These logs were ingested into Splunk to build a real-time **Security Operations Center (SOC) Dashboard**.

## Key Features
* **Log Simulation:** Python script generates 500+ log entries with randomized timestamps, users, and IPs.
* **Data Ingestion:** Configuration of Splunk Source Types for correct field parsing.
* **SPL (Splunk Processing Language):** Advanced queries using `rex` (Regular Expressions) to extract custom fields from raw logs.
* **Threat Visualization:** Interactive dashboards identifying attacker IPs, timeline of events, and targeted user accounts.

## Technologies Used
* **Splunk Enterprise** (SIEM & Data Analysis)
* **Python** (Log Automation)
* **SPL** (Search Processing Language)
* **Git** (Version Control)

## Dashboard Preview
### Security Operations Center (SOC)
*Visualizing the attack vector: Top Malicious IP (Source), Timeline (Time), and Compromised Accounts (Target).*

![Splunk Dashboard](splunk_dashboard.png)

## Project Structure
* `log_generator.py`: Python script that generates the `server_auth.log` file with simulated attack data.
* `queries.spl`: Contains the specific SPL commands and Regex used to extract fields and build the visualizations.
* `splunk_dashboard.png`: Evidence of the final dashboard configuration.

## Technical Implementation (SPL)
I used `rex` to manually extract fields from the raw syslog data where the default parser failed.

**Example: Extracting Source IPs**
```splunk
source="*server_auth.log*" "Failed password"
| rex "from (?<src_ip>\S+) port"
| stats count by src_ip
| sort - count