#!/bin/bash
# deploy-azure.sh

RESOURCE_GROUP="rag-rg"
LOCATION="koreacentral"
REGISTRY="ragsacr"
APP_NAME="rag-api"
ENVIRONMENT="rag-env"

# (구독마다 처음 한 번) 리소스 공급자 등록
az provider register --namespace Microsoft.App
az provider register --namespace Microsoft.OperationalInsights

# 리소스 그룹
az group create --name $RESOURCE_GROUP --location $LOCATION

# Container Registry
az acr create --resource-group $RESOURCE_GROUP --name $REGISTRY --sku Basic

# 빌드 및 푸시
az acr build --registry $REGISTRY --image $APP_NAME:latest -f docker/Dockerfile.api .

# Container Apps 환경
az containerapp env create \
  --name $ENVIRONMENT \
  --resource-group $RESOURCE_GROUP \
  --location $LOCATION

# 앱 배포
az containerapp create \
  --name $APP_NAME \
  --resource-group $RESOURCE_GROUP \
  --environment $ENVIRONMENT \
  --image $REGISTRY.azurecr.io/$APP_NAME:latest \
  --registry-server $REGISTRY.azurecr.io \
  --registry-identity system \
  --target-port 8000 \
  --ingress external \
  --cpu 0.5 \
  --memory 1.0Gi \
  --min-replicas 1 \
  --max-replicas 5 \
  --env-vars "LOG_LEVEL=INFO"
