.PHONY: build up down plan apply destroy format validate lint clean test

# Docker commands
build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

# Terraform commands via Docker
plan:
	docker-compose run --rm terraform terraform plan

apply:
	docker-compose run --rm terraform terraform apply

destroy:
	docker-compose run --rm terraform terraform destroy

format:
	docker-compose run --rm terraform terraform fmt -recursive

validate:
	docker-compose run --rm terraform terraform validate

init:
	docker-compose run --rm terraform terraform init

# Auth proxy
auth-proxy:
	docker-compose up auth-proxy

# Combined workflow
all: format validate plan

# Clean up
clean:
	docker-compose down -v
	docker system prune -f

# Test
test: format validate

