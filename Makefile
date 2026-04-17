.PHONY: test install_deps terraform_init terraform_plan terraform_apply

test:
	python3 -m pytest tests/test_main.py

install_deps:
	pip install -r requirements.txt

terraform_init:
	terraform init

terraform_plan:
	terraform plan

terraform_apply:
	terraform apply