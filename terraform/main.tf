terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 4.0"
    }
  }
}

provider "aws" {
  region = "us-east-1" # Replace with your desired AWS region
}

resource "aws_s3_bucket" "example" {
  bucket = "brothers-tech-poc-bucket" # Replace with a unique bucket name
  acl    = "private"

  tags = {
    Name        = "BrothersTech PoC Bucket"
    Environment = "PoC"
  }
}