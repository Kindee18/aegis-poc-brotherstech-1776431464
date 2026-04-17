# BrothersTech Cloud Infrastructure PoC

This Proof of Concept (PoC) showcases the ability to design, implement, and manage scalable cloud infrastructure using AWS. It demonstrates the following capabilities:

*   **Infrastructure as Code (IaC):** Using Terraform to define and provision AWS resources.
*   **Application Logic:** Python script to interact with AWS services (using mocks).
*   **Testing:** Pytest framework for unit testing the Python logic.
*   **Build Automation:** Makefile for simplified build and test workflows.

## Prerequisites

*   Python 3.6+
*   Terraform
*   AWS Account (for real deployments - but this PoC uses mocks)

## Getting Started

1.  Clone this repository.
2.  Install Python dependencies: `make install_deps`
3.  Run tests: `make test`

## Files

*   `README.md`: This file.
*   `Makefile`: Build automation.
*   `terraform/main.tf`: Terraform configuration for AWS resources.
*   `src/main.py`: Python script with application logic.
*   `tests/test_main.py`: Pytest tests for the Python script.
*   `requirements.txt`: Lists Python dependencies.

## Running Terraform (Not Needed for Mocked Tests)

1.  Initialize Terraform: `make terraform_init`
2.  Plan: `make terraform_plan`
3.  Apply: `make terraform_apply`

## Limitations

*   This PoC uses mocks for AWS interactions. Actual deployment requires proper AWS credentials and resource configuration.
*   The Terraform configuration is basic and can be extended for more complex infrastructure.
*   Error handling and logging in the Python script are simplified for demonstration purposes.

## Future Enhancements

*   Implement real AWS interactions instead of mocks.
*   Extend Terraform configuration to include more AWS resources (e.g., VPC, EC2 instances, S3 buckets).
*   Improve error handling and logging in the Python script.
*   Add CI/CD pipeline for automated deployments.