
# Automated Cloud Infrastructure Monitoring & Incident Management

A Python-based infrastructure monitoring and incident
management system integrating Linux system monitoring,
automated alerts, REST APIs, cron scheduling, and AWS
CloudWatch.

## Key Features

- CPU, memory, and disk utilization monitoring using psutil.
- Threshold-based warning and critical alerts.
- Automated incident creation through a Dockerized REST API.
- Scheduled infrastructure monitoring every 5 minutes.
- AWS CloudWatch integration using Python Boto3.
- Historical EC2 CPU performance data retrieval.
- Automated unit testing and operational logging.

## Technology Stack

- Python 3.12
- Linux / Ubuntu / WSL2
- AWS EC2
- AWS CloudWatch
- AWS CLI v2
- Boto3 and Botocore
- Docker
- REST API
- psutil
- Cron
- Git and GitHub

## System Architecture

```mermaid
flowchart TD
    A[Linux Infrastructure] --> B[Python Monitoring]
    C[Cron Scheduler] --> B
    B --> D[Threshold Analysis]
    D --> E[Operational Logs]
    D --> F[Incident Automation]
    F --> G[Docker REST API]
    H[AWS EC2] --> I[AWS CloudWatch]
    I --> J[Python Boto3 Monitoring]
```

## Project Structure

```text
cloud-infrastructure-monitoring/
├── scripts/
│   ├── monitor.py
│   ├── alerts.py
│   ├── incident_client.py
│   ├── auto_incident.py
│   ├── cloudwatch_monitor.py
│   └── ec2_metrics.py
├── tests/
│   └── test_alerts.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir -p logs
```

## Local Monitoring

```bash
python scripts/monitor.py
python scripts/alerts.py
```

## Incident Management

Start the companion Dockerized Incident REST API
before running incident automation.

Companion repository:
https://github.com/naveen-asic/dockerized-cloud-api

```bash
python scripts/auto_incident.py
```

## Automated Testing

```bash
python -m unittest discover -s tests -v
```

Validation result: 6 out of 6 unit tests passed.

## Cron Automation

Infrastructure monitoring was configured to execute
every five minutes using Linux cron.

Example configuration:

```cron
*/5 * * * * cd /path/to/project && /path/to/project/.venv/bin/python scripts/auto_incident.py >> logs/cron.log 2>&1
```

## AWS CloudWatch Integration

Configure AWS authentication using an authorized IAM
identity before running the cloud monitoring scripts.

```bash
aws login --region ap-southeast-2 --remote
aws sts get-caller-identity

python scripts/cloudwatch_monitor.py
python scripts/ec2_metrics.py
```

## Validation Results

| Validation | Result |
|---|---|
| Automated unit tests | 6/6 passed |
| CloudWatch metric entries discovered | 23 |
| Historical average EC2 CPU | 5.76% |
| Historical maximum EC2 CPU | 26.70% |
| Monitoring interval | 5 minutes |
| AWS region | ap-southeast-2 |
| Automated incident creation | Validated |
| Cron execution | Validated |

The CPU results represent one historical aggregated
CloudWatch datapoint, not a long-term benchmark.

## Security

- AWS credentials are not hardcoded.
- Temporary AWS authentication is supported.
- Private logs and credentials are excluded from Git.
- Least-privilege IAM permissions are recommended.

## Limitations

- CloudWatch integration is read-only.
- AWS metric retrieval is manually executed.
- Custom CloudWatch metric publishing is not implemented.
- Local monitoring runs in the WSL environment.
- The incident workflow requires the companion REST API.
- This is a learning project, not a production-ready system.

## Author

Setteti Naveen Kumar Reddy

## AWS Security Group Audit

Implemented a read-only security audit using AWS Boto3
to identify unrestricted IPv4 and IPv6 inbound rules.

### Execution

```bash
python scripts/security_audit.py
```

### Validation Results

- Security groups scanned: 2
- Unrestricted inbound findings: 0
- AWS region: ap-southeast-2
- No AWS resources or security rules modified.

## Incident Impact Analysis

Implemented rule-based incident impact classification
for CPU, memory, and disk utilization alerts.

### Execution

```bash
python scripts/impact_analysis.py
```

| Resource | Severity | Priority |
|---|---|---|
| CPU | Critical | P1 |
| Memory | Warning | P2 |
| Disk | Critical | P1 |
| CPU | Normal | P4 |

All four simulated scenarios executed successfully.

## Security and Impact Analysis Workflow

```mermaid
flowchart TD
    A[AWS Security Groups] --> B[Security Audit]
    B --> C[Public Access Detection]
    C --> D[Audit Summary]
    E[Simulated Resource Alert] --> F[Severity Analysis]
    F --> G[Priority Classification]
    G --> H[Potential Impact]
    H --> I[Recommended Action]
```

## Additional Limitations

- Security audit checks unrestricted inbound CIDRs only.
- It is not a comprehensive security or compliance audit.
- Incident priorities are illustrative rules.
- Impact analysis uses simulated scenarios and runs
  independently of automated incident creation.

