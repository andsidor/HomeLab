# AWS Support - Refund Request Template
# Użyj tego jako template w AWS Support Ticket

TEMAT (Subject):
─────────────────────────────────────────────────────────────────────────────
Refund request - S3 storage charges caused by poor infrastructure configuration
─────────────────────────────────────────────────────────────────────────────


OPIS (Description):
─────────────────────────────────────────────────────────────────────────────

Hello AWS Support,

I would like to request a billing adjustment/refund for October-November 2026 
due to a configuration issue with my S3 storage.

SITUATION:
──────────
• AWS Account: (twój account ID - znajdziesz w AWS Console)
• Billing Period: October 30 - November 29, 2026
• Total Bill: $68.03
• Issue: S3 storage charges were $54.14 (79.6% of bill)

ROOT CAUSE:
───────────
Poor infrastructure design resulted in excessive S3 Standard storage retention:
- Velero backups accumulated 49,519 objects across 2 buckets (~3.8 GB)
- No lifecycle policy was configured (Glacier transitions missing)
- No versioning suspension policy
- NAT Gateway used instead of Gateway VPC Endpoint (unnecessary data transfer)

RESOLUTION:
───────────
I have now implemented proper cost optimization:
1. S3 Gateway VPC Endpoint (eliminates data transfer charges)
2. Lifecycle policies with 1-day expiration
3. Versioning suspension
4. Result: Costs reduced from $68.03 → $1.34/month (97.9% reduction)

REFUND REQUEST:
───────────────
I request a refund or billing credit for the S3 storage charges caused by this 
misconfiguration:

  • S3 Storage charge: $54.14 (October 30 - November 29, 2026)
  • Reason: Configuration error (not actual usage needed)
  • Requested refund: $54.14 (or pro-rata credit)

This is a one-time situation now resolved with proper infrastructure.

Thank you,
[Twoje imię/email]

─────────────────────────────────────────────────────────────────────────────


TIPS:
─────────────────────────────────────────────────────────────────────────────

1. AWS często przyznaje refund dla "poor configuration" - to nie jest abuse
2. Business Support (12h response) = szybciej niż free support
3. Attachment: Send cost analysis report (jeśli masz)
4. Odpowiadają zazwyczaj w 1-2 dni

MOŻLIWE WYNIKI:
───────────────
✅ Full refund: $54.14 (najlepiej!)
✅ Partial credit: 50% = $27
✅ Full credit na przyszłe miesiące
❌ Reject (rzadko dla config issues)

─────────────────────────────────────────────────────────────────────────────
