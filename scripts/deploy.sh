#!/usr/bin/env bash
set -euo pipefail

echo "Deploying marketing-orchestrator-llm"
echo "1. Build dashboard container"
echo "2. Build orchestrator API container"
echo "3. Apply Terraform and Kubernetes manifests"
