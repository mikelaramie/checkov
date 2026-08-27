---
layout: default
published: true
title: GCP Cloud Storage US location
nav_order: 26
---

# GCP Cloud Storage US location

`CKV_GCP_130` fails Terraform `google_storage_bucket` resources whose `location` is outside the United States or the US multi-region. That includes `EU`, `ASIA`, Europe and Asia regions, and Canada (`northamerica-northeast*`). Omitted `location` passes because the Google provider default is `US`.

Scan a directory of Terraform:

```shell
checkov -d . --check CKV_GCP_130 --framework terraform
```

## What passes

- Multi-region `US` (any casing)
- US regions and zones whose names start with `us-` (for example `us-central1`, `US-EAST1`)
- US dual-region `NAM4`, or a custom dual-region pair whose parts are all US (for example `US-CENTRAL1+US-EAST1`)
- Omitted `location` (provider default `US`)

```hcl
resource "google_storage_bucket" "pass_us_multi" {
  name     = "audit-bucket-us-multi"
  location = "US"
}

resource "google_storage_bucket" "pass_us_region" {
  name     = "audit-bucket-iowa"
  location = "US-CENTRAL1"
}
```

## What fails

- Multi-regions `EU` and `ASIA`
- Non-US regions such as `EUROPE-WEST2`
- Canada: `NORTHAMERICA-NORTHEAST1` / `northamerica-northeast2`

```hcl
resource "google_storage_bucket" "fail_eu" {
  name     = "audit-bucket-eu"
  location = "EU"
}
```

## How to fix

Set `location` to the US multi-region, a US region or zone, or a US dual-region.

See [Cloud Storage locations](https://cloud.google.com/storage/docs/locations) and the Terraform [`google_storage_bucket`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/storage_bucket) resource.

This check covers Cloud Storage only. Other GCP resource types and organization policy `constraints/gcp.resourceLocations` are follow-on work. It is not the same as `CKV_GCP_129` (BigQuery US multi-region only): a bucket in `us-central1` passes here.

## Related checks

| ID | Coverage |
|----|----------|
| `CKV_GCP_130` | This check: Cloud Storage buckets reside in the US |
| `CKV_GCP_28` | Cloud Storage bucket is not anonymously or publicly accessible |
| `CKV_GCP_29` | Uniform bucket-level access |
| `CKV_GCP_62` | Bucket access logging |
| `CKV_GCP_114` | Public access prevention |
| `CKV_GCP_128` | Lifecycle retain and archive |
