terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "6.8.0"
    }
  }
}

provider "google" {
  project = "project-951fb0b6-65b4-4d32-acf"
  region  = "us-east1"
}