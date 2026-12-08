<!-- Rendered from the JSON file of the same name next to this file. Keep both in sync; tests/run_tests.py checks that they agree. -->
# Drata automated tests — catalog
185 Drata tests and the DCF controls they evidence. Results were removed: a test's last result says nothing about today. Use this to know which control has an automated check and which integration it needs. DCF codes referenced here but missing from drata-dcf-controls.md (not enabled in the source workspace): DCF-218, DCF-285, DCF-335, DCF-346, DCF-406.

| Test ID | Name | Category | Integrations | DCF controls |
|---|---|---|---|---|
| 1 | Policies Cover Employee Access | POLICY |  | DCF-1 |
| 2 | Policies Cover Employee Confidentiality | POLICY |  | DCF-1 |
| 3 | Least Privilege Policy for Customer Data Access | POLICY |  | DCF-2 |
| 4 | SSL/TLS on Admin Page of Infrastructure Console | INFRASTRUCTURE | AZURE | DCF-3 |
| 5 | A Version Control System is being Used | IN_DRATA |  | DCF-4 |
| 6 | Only Authorized Employees Access Version Control | VERSION_CONTROL | GITHUB | DCF-4 |
| 7 | Only Authorized Employees Change Code | VERSION_CONTROL | GITHUB | DCF-4 |
| 8 | Formal Code Review Process | VERSION_CONTROL | GITHUB | DCF-5 |
| 9 | Production Code Changes Restricted | VERSION_CONTROL | GITHUB | DCF-6 |
| 11 | Contact Information Available to Customers | IN_DRATA |  | DCF-8 |
| 12 | Process for Responsible Disclosure | POLICY |  | DCF-9 |
| 13 | System Access Control Policy | POLICY |  | DCF-10 |
| 16 | Information Security Policy | POLICY |  | DCF-13 |
| 17 | Maintains Organization Chart | IN_DRATA |  | DCF-14 |
| 18 | Risk Assessment Policy | POLICY |  | DCF-15 |
| 21 | Vulnerability Scanning | IN_DRATA |  | DCF-18 |
| 26 | Security Issues are Prioritized | TICKETING | JIRA | DCF-23 |
| 27 | SLA for Security Bugs | POLICY |  | DCF-24 |
| 28 | Disaster Recovery Plan | POLICY |  | DCF-25 |
| 32 | Policies for Tracking Security Items | POLICY |  | DCF-28 |
| 33 | Incident Response Plan (IRP) | POLICY |  | DCF-159 |
| 34 | IRP Designates Responsible Team Members | POLICY |  | DCF-29 |
| 35 | IRP Includes Lessons Learned | POLICY |  | DCF-30 |
| 36 | Has a SDLC Policy | POLICY |  | DCF-31 |
| 37 | Has Security Policies | POLICY |  | DCF-32 |
| 38 | Policies are Acknowledged by Employees | POLICY |  | DCF-32 |
| 39 | Security Policies are Reviewed | POLICY |  | DCF-33 |
| 40 | Security Team Designated | POLICY |  | DCF-34 |
| 42 | Policies for Security Awareness Training | POLICY |  | DCF-36 |
| 43 | Security Awareness Training Completed | IN_DRATA |  | DCF-36 |
| 44 | Acceptable Use Policy | POLICY |  | DCF-37 |
| 45 | Employees Acknowledge the Acceptable Use Policy | POLICY |  | DCF-37 |
| 46 | Performance Evaluation Process | IN_DRATA |  | DCF-38 |
| 47 | Employee Background Checks | IN_DRATA |  | DCF-39 |
| 48 | Contractors Acknowledge The Code of Conduct | POLICY |  | DCF-40 |
| 49 | Contractors Acknowledge the Acceptable Use Policy | POLICY |  | DCF-40 |
| 50 | Contractor Background Checks | IN_DRATA |  | DCF-40 |
| 51 | Independent Board of Directors | IN_DRATA |  | DCF-41 |
| 54 | Formal Code of Conduct | POLICY |  | DCF-44 |
| 55 | Employees Acknowledge the Code of Conduct | POLICY |  | DCF-44 |
| 56 | Data Protection Policy | POLICY |  | DCF-45 |
| 57 | Employees Acknowledge Data Protection Policy | POLICY |  | DCF-45 |
| 58 | New Hire Contracts | IN_DRATA |  | DCF-46 |
| 59 | Job Descriptions | IN_DRATA |  | DCF-47 |
| 60 | Engineering Job Description | IN_DRATA |  | DCF-47 |
| 61 | Screen Lock Required on Employee Computers | AGENT |  | DCF-48 |
| 62 | Password Manager Required | POLICY |  | DCF-49 |
| 63 | Password Manager Records on Employee Computers | AGENT |  | DCF-49 |
| 64 | Malware Detection Software Installed on Employee Computers | AGENT |  | DCF-50 |
| 65 | Security Patches Auto-Applied on Employee Computers | AGENT |  | DCF-51 |
| 66 | Hard-Disk Encryption Enabled on Employee Computers | AGENT |  | DCF-52 |
| 67 | Cryptography Policy | POLICY |  | DCF-53 |
| 69 | Customer Data in Cloud Storage is Encrypted at Rest | INFRASTRUCTURE | AZURE | DCF-54 |
| 70 | SSL/TLS Enforced on Company Website | IN_DRATA |  | DCF-55 |
| 71 | SSL/TLS Configuration has No Known Issues | IN_DRATA |  | DCF-55 |
| 72 | SSL Certificate has Not Expired | IN_DRATA |  | DCF-55 |
| 83 | MSAs Offered to Customers | IN_DRATA |  | DCF-64 |
| 84 | Privacy Policy Publicly Available | IN_DRATA |  | DCF-65 |
| 85 | Terms of Service Publicly Available | IN_DRATA |  | DCF-66 |
| 86 | MFA on Identity Provider | IDENTITY | MICROSOFT_365 | DCF-67 |
| 87 | MFA on Version Control System | VERSION_CONTROL | GITHUB | DCF-67 |
| 88 | MFA on Cloud Infrastructure | INFRASTRUCTURE | AZURE | DCF-67 |
| 89 | Internal Password Policy for Employees | POLICY |  | DCF-68 |
| 94 | Terminated Version Control Accounts Removed | VERSION_CONTROL | GITHUB | DCF-70 |
| 95 | Infrastructure Accounts Properly Removed | INFRASTRUCTURE | AZURE | DCF-70 |
| 96 | Employees have Unique Email Accounts | IDENTITY | MICROSOFT_365 | DCF-71 |
| 97 | Employees have Unique Version Control Accounts | VERSION_CONTROL | GITHUB | DCF-71 |
| 98 | Employees have Unique Infrastructure Accounts | INFRASTRUCTURE | AZURE | DCF-71 |
| 104 | Cloud Storage Public Access Disabled | INFRASTRUCTURE | AZURE | DCF-75 |
| 106 | Has a Backup Policy | POLICY |  | DCF-169 |
| 107 | Database Backups | INFRASTRUCTURE | AZURE | DCF-77, DCF-99 |
| 108 | Cloud Storage Buckets Versioned | INFRASTRUCTURE | AZURE | DCF-78 |
| 109 | Logs are Centrally Stored | OBSERVABILITY |  | DCF-79 |
| 110 | Only Authorized Users can Access Log Sinks | OBSERVABILITY |  | DCF-79 |
| 111 | Logs are Retained for 365 Days | OBSERVABILITY |  | DCF-80 |
| 112 | Database CPU Monitored | OBSERVABILITY | AZURE | DCF-81, DCF-86 |
| 113 | Database Free Storage Space Monitored | OBSERVABILITY | AZURE | DCF-81, DCF-86 |
| 114 | Database Read I/O Monitored | OBSERVABILITY | AZURE | DCF-81, DCF-86 |
| 116 | NoSQL Cluster CPU Load Monitored | OBSERVABILITY |  | DCF-83 |
| 117 | NoSQL Cluster Storage Utilization Monitored | INFRASTRUCTURE | AZURE | DCF-83, DCF-86 |
| 118 | Infrastructure Instance CPU Monitored | OBSERVABILITY | AZURE | DCF-84, DCF-86 |
| 121 | Logs Monitored for Suspicious Activity | OBSERVABILITY |  | DCF-87 |
| 123 | Cloud Infrastructure Linked to Drata | INFRASTRUCTURE | AZURE | DCF-89 |
| 127 | Security Policies Cover Encryption | POLICY |  | DCF-93, DCF-181 |
| 128 | Physical Security Policy | POLICY |  | DCF-94 |
| 129 | Capacity and Usage Monitoring | OBSERVABILITY |  | DCF-95 |
| 131 | Autoscaling Configurations in Place | INFRASTRUCTURE |  | DCF-97 |
| 132 | Daily Backups Monitored | INFRASTRUCTURE |  | DCF-99 |
| 133 | Failed Backup Alerts Being Sent | INFRASTRUCTURE |  | DCF-99 |
| 134 | Failed Backups Addressed in Timely Manner | INFRASTRUCTURE |  | DCF-99 |
| 136 | Data Retention Policy | POLICY |  | DCF-101 |
| 137 | Data Classification Policy | POLICY |  | DCF-102 |
| 138 | Deleting Customer Data Upon Terminated Contract | POLICY |  | DCF-103 |
| 141 | Clean Desk Policy | POLICY |  | DCF-106 |
| 143 | Sensitive Data Disposal Policy | POLICY |  | DCF-107 |
| 190 | Policies are Acknowledged by Contractors | POLICY |  | DCF-32 |
| 191 | Contractors Acknowledge the Data Protection Policy | POLICY |  | DCF-45 |
| 199 | Former Personnel Offboarded | IN_DRATA |  | DCF-43 |
| 205 | CloudTrail Log File Integrity Validation Enabled | INFRASTRUCTURE |  | DCF-478 |
| 206 | SQL freeable memory monitored | INFRASTRUCTURE |  | DCF-86 |
| 208 | Excessive Privileges Assigned | OBSERVABILITY |  | DCF-59, DCF-326, DCF-776 |
| 209 | External Exposure of Cloud Resources | OBSERVABILITY |  | DCF-75, DCF-85, DCF-218 |
| 210 | Encryption in Transit | OBSERVABILITY |  | DCF-55 |
| 212 | Critical Vulnerabilities Addressed (AWS Inspector) | OBSERVABILITY |  | DCF-18 |
| 213 | High Vulnerabilities Addressed (AWS Inspector) | OBSERVABILITY |  | DCF-18 |
| 214 | MFA for AWS Root Account | INFRASTRUCTURE |  | DCF-90 |
| 215 | AWS IAM Password Minimum Length | INFRASTRUCTURE |  | DCF-68, DCF-346 |
| 216 | AWS IAM Password Reuse | INFRASTRUCTURE |  | DCF-350 |
| 217 | AWS IAM Group-Based Access Control | INFRASTRUCTURE |  | DCF-776 |
| 218 | AWS EBS Volume Encryption | INFRASTRUCTURE |  | DCF-54 |
| 219 | AWS RDS Auto Minor Version Upgrade | INFRASTRUCTURE |  | DCF-152 |
| 220 | AWS RDS Public Access Restricted | INFRASTRUCTURE |  | DCF-75 |
| 221 | AWS S3 Bucket Access Logging | INFRASTRUCTURE |  | DCF-406 |
| 222 | AWS CloudTrail Logs Encrypted | INFRASTRUCTURE |  | DCF-54 |
| 223 | AWS CMK Rotation | INFRASTRUCTURE |  | DCF-779 |
| 224 | AWS VPC Flow Logging | INFRASTRUCTURE |  | DCF-406 |
| 225 | Hardware MFA for AWS Root Account | INFRASTRUCTURE |  | DCF-90 |
| 226 | AWS S3 Object-Level Logging for Read & Write Events | INFRASTRUCTURE |  | DCF-406 |
| 227 | AWS Network ACLs Public Remote Server Administration Access Restricted | INFRASTRUCTURE |  | DCF-73 |
| 228 | AWS Security Groups Restrict Public RDP Access | INFRASTRUCTURE |  | DCF-73 |
| 229 | AWS IAM Unused Credentials | INFRASTRUCTURE |  | DCF-335 |
| 230 | AWS IAM Principle of Least Privilege | INFRASTRUCTURE |  | DCF-776 |
| 231 | AWS EFS Encrypted at Rest | INFRASTRUCTURE |  | DCF-54 |
| 232 | AWS IAM Access Key Rotation | INFRASTRUCTURE |  | DCF-783 |
| 233 | AWS VPC Default Security Groups Restrict All Traffic | INFRASTRUCTURE |  | DCF-85 |
| 234 | AWS S3 HTTP Requests Denied | INFRASTRUCTURE |  | DCF-55 |
| 235 | Critical Vulnerabilities Addressed (Tenable Vulnerability Management) | OBSERVABILITY |  | DCF-18 |
| 236 | High Vulnerabilities Addressed (Tenable Vulnerability Management) | OBSERVABILITY |  | DCF-18 |
| 237 | Critical Vulnerabilities Addressed (Snyk) | OBSERVABILITY |  | DCF-18 |
| 238 | High Vulnerabilities Addressed (Snyk) | OBSERVABILITY |  | DCF-18 |
| 239 | Critical Vulnerabilities Addressed (Semgrep) | OBSERVABILITY |  | DCF-18 |
| 240 | High Vulnerabilities Addressed (Semgrep) | OBSERVABILITY |  | DCF-18 |
| 241 | Critical Vulnerabilities Addressed (Qualys) | OBSERVABILITY |  | DCF-18 |
| 242 | High Vulnerabilities Addressed (Qualys) | OBSERVABILITY |  | DCF-18 |
| 243 | Azure Log Alert for Create Policy Assignment | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 244 | Azure Log Alert for Delete Public IP Address | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 245 | Azure Log Alert for Delete Policy Assignment | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 246 | Azure Log Alert for Create or Update Network Security Group | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 247 | Azure Log Alert for Delete Network Security Group | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 248 | Azure Log Alert for Create or Update Security Solution | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 249 | Azure Log Alert for Delete Security Solution | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 250 | Azure Log Alert for Create or Update SQL Server Firewall Rule | INFRASTRUCTURE |  | DCF-86, DCF-406, DCF-407 |
| 251 | Azure Log Alert for Delete SQL Server Firewall Rule | INFRASTRUCTURE |  | DCF-86, DCF-406, DCF-407 |
| 252 | Azure Log Alert for Create or Update Public IP Address rule | INFRASTRUCTURE | AZURE | DCF-86, DCF-406, DCF-407 |
| 253 | Azure Storage Accounts Accessed Via Private Endpoints | INFRASTRUCTURE | AZURE | DCF-55, DCF-748 |
| 254 | Azure Key Vaults Key Expiration | INFRASTRUCTURE |  | DCF-779 |
| 256 | Azure SQL Servers Auditing | INFRASTRUCTURE | AZURE | DCF-406, DCF-407 |
| 263 | Azure Storage Accounts Secure TLS Configuration | INFRASTRUCTURE | AZURE | DCF-55, DCF-285 |
| 268 | Azure Network Security Group SSH Public Access Restricted | INFRASTRUCTURE | AZURE | DCF-73 |
| 269 | Azure App Service Web App Redirects HTTP Traffic to HTTPS | INFRASTRUCTURE | AZURE | DCF-55 |
| 270 | Azure SQL Data Encryption | INFRASTRUCTURE |  | DCF-54 |
| 282 | Critical Vulnerabilities Addressed (CrowdStrike Falcon Exposure Management) | OBSERVABILITY |  | DCF-18 |
| 283 | High Vulnerabilities Addressed (CrowdStrike Falcon Exposure Management) | OBSERVABILITY |  | DCF-18 |
| 284 | Critical Vulnerabilities Addressed (SentinelOne Singularity Vulnerability Management) | OBSERVABILITY |  | DCF-18 |
| 285 | High Vulnerabilities Addressed (SentinelOne Singularity Vulnerability Management) | OBSERVABILITY |  | DCF-18 |
| 286 | Critical Vulnerabilities Addressed (Microsoft Defender Vulnerability Management) | OBSERVABILITY |  | DCF-18 |
| 287 | High Vulnerabilities Addressed (Microsoft Defender Vulnerability Management) | OBSERVABILITY |  | DCF-18 |
| 288 | Critical Vulnerabilities Addressed (Rapid7) | OBSERVABILITY |  | DCF-18 |
| 289 | High Vulnerabilities Addressed (Rapid7) | OBSERVABILITY |  | DCF-18 |
| 290 | AWS Database Writes I/O Monitored | INFRASTRUCTURE |  | DCF-86 |
| 291 | AWS Security Groups HTTP Access Restricted | INFRASTRUCTURE |  | DCF-85 |
| 292 | AWS EC2 Instances IMDSv1 Disabled | INFRASTRUCTURE |  | DCF-12 |
| 293 | AWS Classic Load Balancer Latency Monitored | INFRASTRUCTURE |  | DCF-86 |
| 294 | AWS Application Load Balancer Target Response Time Monitored | INFRASTRUCTURE |  | DCF-86 |
| 295 | AWS Classic Load Balancer Server Errors Monitored | INFRASTRUCTURE |  | DCF-86 |
| 296 | AWS Application Load Balancer Server Errors Monitored | INFRASTRUCTURE |  | DCF-86 |
| 297 | AWS Classic Load Balancer Unhealthy Hosts Monitored | INFRASTRUCTURE |  | DCF-86 |
| 298 | AWS Application Load Balancer Unhealthy Hosts Monitored | INFRASTRUCTURE |  | DCF-86 |
| 299 | AWS Application Load Balancer Redirects HTTP to HTTPS | INFRASTRUCTURE |  | DCF-55 |
| 300 | AWS Lambda Error Rate Monitored | INFRASTRUCTURE |  | DCF-86 |
| 301 | AWS DynamoDB Point-in-Time Recovery Enabled | INFRASTRUCTURE |  | DCF-86 |
| 313 | Critical Vulnerabilities Addressed (Arnica) | OBSERVABILITY |  | DCF-18 |
| 314 | High Vulnerabilities Addressed (Arnica) | OBSERVABILITY |  | DCF-18 |
| 315 | Critical Vulnerabilities Addressed (Aikido) | OBSERVABILITY | LEEN_AIKIDO | DCF-18 |
| 316 | High Vulnerabilities Addressed (Aikido) | OBSERVABILITY | LEEN_AIKIDO | DCF-18 |
| 317 | Critical Vulnerabilities Addressed (Wiz Vulnerability Management) | OBSERVABILITY | LEEN_WIZ_VMS | DCF-18 |
| 318 | High Vulnerabilities Addressed (Wiz Vulnerability Management) | OBSERVABILITY | LEEN_WIZ_VMS | DCF-18 |
| 319 | Critical Vulnerabilities Addressed (Wiz Code) | OBSERVABILITY | LEEN_WIZ_CODE | DCF-18 |
| 320 | High Vulnerabilities Addressed (Wiz Code) | OBSERVABILITY | LEEN_WIZ_CODE | DCF-18 |
| 323 | Critical Vulnerabilities Addressed (Orca Security) | OBSERVABILITY | LEEN_ORCA_SECURITY | DCF-18 |
| 324 | High Vulnerabilities Addressed (Orca Security) | OBSERVABILITY | LEEN_ORCA_SECURITY | DCF-18 |
| 325 | Critical Vulnerabilities Addressed (Upwind) | OBSERVABILITY | LEEN_UPWIND | DCF-18 |
| 326 | High Vulnerabilities Addressed (Upwind) | OBSERVABILITY | LEEN_UPWIND | DCF-18 |
| 327 | Critical Vulnerabilities Addressed (GitLab) | OBSERVABILITY | LEEN_GITLAB_VMS | DCF-18 |
| 328 | High Vulnerabilities Addressed (GitLab) | OBSERVABILITY | LEEN_GITLAB_VMS | DCF-18 |
