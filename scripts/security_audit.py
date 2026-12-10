
import boto3

REGION = "ap-southeast-2"

ec2 = boto3.client("ec2", region_name=REGION)

print("=== AWS SECURITY GROUP AUDIT ===")
print(f"Region: {REGION}")

total_groups = 0
findings = 0

paginator = ec2.get_paginator("describe_security_groups")

for page in paginator.paginate():
    for group in page["SecurityGroups"]:
        total_groups += 1
        name = group["GroupName"]
        exposed = False

        print(f"\nSecurity Group: {name}")

        for rule in group["IpPermissions"]:
            protocol = rule["IpProtocol"]
            start = rule.get("FromPort", "ALL")
            end = rule.get("ToPort", "ALL")

            ipv4 = [
                item["CidrIp"]
                for item in rule.get("IpRanges", [])
            ]

            ipv6 = [
                item["CidrIpv6"]
                for item in rule.get("Ipv6Ranges", [])
            ]

            if "0.0.0.0/0" in ipv4 or "::/0" in ipv6:
                exposed = True
                findings += 1

                print(
                    f"WARNING: Public inbound access | "
                    f"Protocol: {protocol} | "
                    f"Ports: {start}-{end}"
                )

        if not exposed:
            print("PASS: No unrestricted inbound rules")

print("\n=== AUDIT SUMMARY ===")
print(f"Security groups scanned: {total_groups}")
print(f"Public access findings: {findings}")
print("Audit completed.")
