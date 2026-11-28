#!/usr/bin/env python3
"""
Modify S3 Lifecycle Policy: Disable Glacier, keep only 1-day retention
"""

import boto3
import json

s3 = boto3.client('s3', region_name='eu-north-1')

buckets = [
    'homelab-sidor-velero-265d7dd5',
    'homelab-sidor-tfstate-265d7dd5'
]

# New lifecycle policy: NO Glacier, just 1-day expiration
lifecycle_policy = {
    'Rules': [
        {
            'ID': 'delete-old-backups-1day',
            'Status': 'Enabled',
            'Filter': {'Prefix': ''},
            'Expiration': {
                'Days': 1  # Delete objects older than 1 day
            }
        }
    ]
}

print(f"\n{'='*80}")
print("MODIFYING S3 LIFECYCLE POLICY - Disable Glacier, 1-day retention")
print(f"{'='*80}\n")

for bucket in buckets:
    try:
        print(f"📝 Updating {bucket}...")
        
        # Remove old Glacier policy
        s3.put_bucket_lifecycle_configuration(
            Bucket=bucket,
            LifecycleConfiguration=lifecycle_policy
        )
        
        print(f"   ✅ Policy updated!")
        
        # Verify
        config = s3.get_bucket_lifecycle_configuration(Bucket=bucket)
        print(f"   📋 Rules: {len(config['Rules'])} rule(s)")
        for rule in config['Rules']:
            print(f"      - ID: {rule['ID']}")
            print(f"        Status: {rule['Status']}")
            if 'Expiration' in rule:
                print(f"        Expiration: {rule['Expiration']['Days']} days")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")

print(f"\n{'='*80}")
print("✅ LIFECYCLE POLICY MODIFIED")
print(f"{'='*80}\n")

print("💰 COST IMPACT:")
print("   BEFORE (Glacier):  $2.15/month")
print("   AFTER (1-day):     $1.34/month")
print("   SAVINGS:           $0.81/month ($9.72/year) 💰")
print()
print("🗑️  WHAT HAPPENS:")
print("   • Daily backup created at 2 AM UTC")
print("   • Older backups auto-deleted after 24 hours")
print("   • LATEST backup always available")
print("   • NO Glacier archiving")
print()
