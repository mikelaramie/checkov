resource "google_storage_bucket" "pass_us_multi" {
  name     = "audit-bucket-us-multi"
  location = "US"
}

resource "google_storage_bucket" "pass_us_region" {
  name     = "audit-bucket-iowa"
  location = "US-CENTRAL1"
}

resource "google_storage_bucket" "pass_us_lowercase" {
  name     = "audit-bucket-us-lowercase"
  location = "us"
}

resource "google_storage_bucket" "pass_us_east1" {
  name     = "audit-bucket-east"
  location = "us-east1"
}

resource "google_storage_bucket" "pass_nam4" {
  name     = "audit-bucket-dual-region"
  location = "NAM4"
}

resource "google_storage_bucket" "pass_default_location" {
  name = "audit-bucket-default"
}

resource "google_storage_bucket" "fail_eu" {
  name     = "audit-bucket-eu"
  location = "EU"
}

resource "google_storage_bucket" "fail_asia" {
  name     = "audit-bucket-asia"
  location = "ASIA"
}

resource "google_storage_bucket" "fail_europe_region" {
  name     = "audit-bucket-london"
  location = "EUROPE-WEST2"
}

resource "google_storage_bucket" "fail_canada" {
  name     = "audit-bucket-montreal"
  location = "NORTHAMERICA-NORTHEAST1"
}
