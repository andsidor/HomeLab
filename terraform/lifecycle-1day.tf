# S3 Bucket Lifecycle Policy - 1 Day Retention (NO Glacier)
# This keeps only the latest daily backup, auto-deletes older ones

resource "aws_s3_bucket_lifecycle_configuration" "velero_bucket_1day" {
  bucket = "homelab-sidor-velero-265d7dd5"

  rule {
    id     = "delete-old-backups-1day"
    status = "Enabled"

    expiration {
      days = 1  # Delete objects older than 1 day
    }

    # Explicitly disable Glacier transitions
    # (remove old transitions if they exist)
  }

  # Remove versioning retention to save even more
  rule {
    id     = "delete-old-versions"
    status = "Enabled"

    noncurrent_version_expiration {
      days = 0  # Delete all old versions immediately
    }
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "tfstate_bucket_1day" {
  bucket = "homelab-sidor-tfstate-265d7dd5"

  rule {
    id     = "delete-old-tfstate-1day"
    status = "Enabled"

    expiration {
      days = 1  # Delete objects older than 1 day
    }
  }

  rule {
    id     = "delete-old-versions"
    status = "Enabled"

    noncurrent_version_expiration {
      days = 0  # Delete all old versions immediately
    }
  }
}

# Output for verification
output "lifecycle_policy_velero" {
  value       = "1-day retention, NO Glacier, auto-delete enabled"
  description = "Velero bucket lifecycle configuration"
}

output "lifecycle_policy_tfstate" {
  value       = "1-day retention, NO Glacier, auto-delete enabled"
  description = "TFState bucket lifecycle configuration"
}
